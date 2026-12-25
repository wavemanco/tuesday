#!/usr/bin/env python3
"""Each skill's fingerprint: one hash of the exact files the plugin installs for it.

Tuesday ships as one product, and a module whose installed text is unchanged is never
re-measured: its last results stand. A fingerprint is what "unchanged" means. It is the
sha256 over every file under dist/plugin/tuesday/skills/<skill>/, in sorted path order, each
fed as its path relative to that folder, a NUL, its bytes and a NUL (sync.tree_digest, the
hash builds_sha256 takes over dist/claude-code/). It reads the plugin as ci/package.py writes
it, and refuses to print a fingerprint of a plugin folder that is not what ci/package.py would
write from the sources now, since that would describe a stale build rather than the text.

evals/fingerprints.json records the fingerprints of the text last measured; evals/README.md
says which text that is and when the record moves.

    python ci/fingerprints.py                                  # print each skill's fingerprint
    python ci/fingerprints.py --check evals/fingerprints.json  # exit 1 naming each skill that differs
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sync
from check_skills import PLUGIN, REPO, builds

INSTALLED = PLUGIN / "skills"


def fingerprint(folder: Path) -> str:
    """The fingerprint of one installed skill folder."""
    return sync.tree_digest({p.relative_to(folder).as_posix(): p.read_bytes()
                             for p in folder.rglob("*") if p.is_file()})


def fingerprints(installed: Path = INSTALLED) -> dict[str, str]:
    """Every skill folder the plugin installs, by name, and its fingerprint."""
    if not installed.is_dir():
        return {}
    return {folder.name: fingerprint(folder) for folder in sorted(installed.iterdir()) if folder.is_dir()}


def stale(installed: Path = INSTALLED) -> list[str]:
    """The files under the plugin's skills/ that are not what ci/package.py would write now."""
    prefix = f"{installed.relative_to(REPO).as_posix()}/"
    wanted = {name: data for name, data in builds().items() if name.startswith(prefix)}
    found = {p.relative_to(REPO).as_posix(): p.read_bytes()
             for p in installed.rglob("*") if p.is_file()} if installed.is_dir() else {}
    return sorted(n for n in set(wanted) | set(found) if wanted.get(n) != found.get(n))


def main() -> int:
    parser = argparse.ArgumentParser(description="Print each installed skill's fingerprint, or check them "
                                                 "against a record.")
    parser.add_argument("--check", metavar="FILE",
                        help="a JSON record, skill name to fingerprint: exit 1 naming each skill that differs")
    args = parser.parse_args()

    where = INSTALLED.relative_to(REPO).as_posix()
    out_of_date = stale()
    if out_of_date:
        print(f"{where}/ is not what ci/package.py writes from the sources ({', '.join(out_of_date[:3])}"
              f"{', …' if len(out_of_date) > 3 else ''}) — run python ci/package.py, then fingerprint")
        return 2
    now = fingerprints()
    if not now:
        print(f"{where}/ holds no skill folder — run python ci/package.py")
        return 2
    width = max(map(len, now))
    for name, value in now.items():
        print(f"  {name:<{width}}  {value}")
    if not args.check:
        return 0

    try:
        record = json.loads(Path(args.check).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"\n{args.check} cannot be read as JSON: {exc}")
        return 2
    if not isinstance(record, dict) or not all(isinstance(v, str) for v in record.values()):
        print(f"\n{args.check} is not a record of fingerprints: a JSON object, skill name to sha256")
        return 2
    differ = sorted(n for n in set(now) | set(record) if now.get(n) != record.get(n))
    print()
    for name in differ:
        state = ("is installed but not in the record" if name not in record
                 else "is in the record but not installed" if name not in now
                 else f"differs: the record holds {record[name]}")
        print(f"  DIFFERS  {name} {state}")
    if differ:
        print(f"\n{len(differ)} skill(s) differ from {args.check}: {', '.join(differ)}. Their installed text "
              f"is not the text last measured.")
        return 1
    print(f"Every fingerprint matches {args.check} ({len(now)} skills).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
