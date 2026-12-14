"""Shared expectation clauses: one wording per rule, however many fixtures grade it.

A rule that several fixtures grade used to be written into each expectation by
hand — the accounting labels eight times, the question-premise rule eight times,
the count ban three times — and every change to the rule reached some copies and
not others. The skill then said one thing and a grader read another on the same
run. A clause is now defined once, under the top-level `"clauses"` key of a
skill's evals.json, and an expectation includes it as `{{name}}`. Everything that
reads a fixture — the eval runner, the CI gate, the self-tests — reads it through
`load_cases`, so what a grader is shown is the expanded text and nothing else.

A fixture whose test turns on how old something is when the run reads it writes
those dates relative to the run, `{{date-4m:month year}}`, because an absolute
date ages: mock-interview eval 8's interviews were "on 21 October", and every run
after that date was shown interviews already past (evals/README.md, "Dates
relative to the run"). `dated` writes them out for one run's date, or for the
fixture's `date_anchor` when the run recorded none.
"""

from __future__ import annotations

import calendar
import datetime
import json
import re
from pathlib import Path

CLAUSE_REF = re.compile(r"\{\{([a-z0-9_]+)\}\}")
EXPANDED_FIELDS = ("expectations", "expected_output")

# A date relative to the run: offsets in days, months or years, applied in the order
# written, then one of four forms. `{{date:day month year}}` is the run's own date.
DATE_FORMS = ("day month year", "day month", "month year", "year")
DATE_REF = re.compile(r"\{\{date((?:[+-]\d+[dmy])*):(" + "|".join(DATE_FORMS) + r")\}\}")
DATE_OPEN = "{{date"
DATE_ANCHOR = "date_anchor"
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December")


class ClauseError(ValueError):
    """A fixture names a clause its file does not define."""


def expand_text(text: str, clauses: dict[str, str], where: str) -> str:
    def swap(match: re.Match) -> str:
        name = match.group(1)
        if name not in clauses:
            raise ClauseError(f"{where}: {{{{{name}}}}} names no clause in this file's \"clauses\"")
        return clauses[name]
    return CLAUSE_REF.sub(swap, text)


def expand_spec(spec) -> list[dict]:
    """The cases of a parsed evals.json, with every clause reference expanded."""
    if isinstance(spec, list):
        return spec
    clauses = spec.get("clauses") or {}
    if not isinstance(clauses, dict) or any(not isinstance(v, str) for v in clauses.values()):
        raise ClauseError("\"clauses\" must map names to strings")
    cases = spec.get("evals")
    if not isinstance(cases, list):
        return cases
    out = []
    for case in cases:
        if not isinstance(case, dict):
            out.append(case)
            continue
        case = dict(case)
        label = f"eval {case.get('id')}"
        for field in EXPANDED_FIELDS:
            value = case.get(field)
            if isinstance(value, str):
                case[field] = expand_text(value, clauses, f"{label} {field}")
            elif isinstance(value, list):
                case[field] = [expand_text(v, clauses, f"{label} {field} #{n}") if isinstance(v, str) else v
                               for n, v in enumerate(value, 1)]
        out.append(case)
    return out


def load_cases(path: Path, module_dir: Path | None = None) -> list[dict]:
    """Read an evals.json and return its cases with clauses expanded. A case's `seed` (files the runner copies
    into its room before the session starts, evals/README.md, "Seeded rooms") is held to seed_problems,
    its sources read from `module_dir`: the module's folder, by default the folder above the file's `evals/`
    for a module's own evals.json. Raises SeedError for a seed that breaks a rule."""
    path = Path(path)
    cases = expand_spec(json.loads(path.read_text(encoding="utf-8")))
    if module_dir is None and path.parent.name == "evals":
        module_dir = path.parent.parent
    for case in cases if isinstance(cases, list) else []:
        if isinstance(case, dict) and SEED_KEY in case:
            problems = seed_problems(case, module_dir)
            if problems:
                raise SeedError(f"eval {case.get('id')}: " + "; ".join(problems))
    return cases


# --- Seeded rooms ---------------------------------------------------------------------------------
#
# A fixture may start in a room that already holds files, as a candidate's working folder does: a dossier an
# earlier session saved in job-search/<employer>-<role>/ (interaction-grammar.md §9). Its `seed` lists them,
# each {"path": where in the room, "source": the file in the module's folder}; the runner copies each source
# to its path before the session starts (run_fixtures.seed_room) and records what it placed.

SEED_KEY = "seed"
# The project layout installs the module under the room's .claude/, which a seed may not reach.
SEED_RESERVED = (".claude",)


class SeedError(ClauseError):
    """A case's seed breaks a rule seed_problems holds it to."""


def relative_path_problem(value, what: str) -> str | None:
    """Why `value` is not a relative path inside its base: a non-empty string, `/`-separated, with no
    absolute start, drive, backslash, `~`, `.` or `..` part and no empty part. None when it is one."""
    if not isinstance(value, str) or not value.strip():
        return f"{what} {value!r} is not a path"
    if value.startswith(("/", "~")) or re.match(r"^[A-Za-z]:", value) or "\\" in value:
        return f"{what} {value!r} is absolute; it is a path relative to its base"
    parts = value.split("/")
    if any(p in ("", ".", "..") for p in parts):
        return f"{what} {value!r} has an empty, '.' or '..' part; it is a plain relative path"
    return None


def attached_paths(case: dict) -> list[str]:
    """The files a case says are attached (`files`: each a path, or an object naming one by `path` or `name`)."""
    found = []
    for entry in case.get("files") or [] if isinstance(case.get("files"), list) else []:
        if isinstance(entry, dict):
            entry = entry.get("path") or entry.get("name")
        if isinstance(entry, str) and entry.strip():
            value = entry.strip()
            while value.startswith("./"):
                value = value[2:]
            found.append(value)
    return found


def seed_problems(case: dict, module_dir: Path | None) -> list[str]:
    """Why a case's `seed` cannot be placed as written; [] when it can.

    The seed is a non-empty list of {"path", "source"}. Each `path` is relative to the room (no absolute
    path, no `..`), outside the install's `.claude/`, and distinct, neither one seed's path a folder of
    another's; none is an attached file's (`files`), which a seed would overwrite. Each `source` is relative
    to the module's folder, no `..`, and names a file there (read when `module_dir` is given)."""
    seeds = case.get(SEED_KEY)
    if not isinstance(seeds, list) or not seeds:
        return [f"seed is {seeds!r}, not a non-empty list of {{path, source}}"]
    problems, paths = [], []
    attached = set(attached_paths(case))
    for n, entry in enumerate(seeds, 1):
        if not isinstance(entry, dict) or set(entry) != {"path", "source"}:
            problems.append(f"seed {n} is not exactly {{path, source}}")
            continue
        path, source = entry["path"], entry["source"]
        why = relative_path_problem(path, f"seed {n} path")
        if why:
            problems.append(why)
        elif path.split("/")[0] in SEED_RESERVED:
            problems.append(f"seed {n} path {path!r} is inside {path.split('/')[0]}/, where the module is installed")
        else:
            if path in attached:
                problems.append(f"seed {n} path {path!r} is an attached file's, which the seed would overwrite")
            for other in paths:
                if other == path:
                    problems.append(f"two seeds write {path!r}")
                elif path.startswith(other + "/") or other.startswith(path + "/"):
                    problems.append(f"seed paths {other!r} and {path!r}: one is a folder of the other")
            paths.append(path)
        why = relative_path_problem(source, f"seed {n} source")
        if why:
            problems.append(why)
        elif module_dir is not None:
            base = Path(module_dir).resolve()
            target = (base / source).resolve()
            if base not in target.parents or not target.is_file():
                problems.append(f"seed {n} source {source!r} is no file in {Path(module_dir).name}/")
    return problems


def clause_refs(path: Path) -> dict:
    """{case id: [the clause names each expectation includes, in order]}, read from an evals.json
    before expansion: which expectations grade a rule written once (compare_arms' truthfulness
    rows read them)."""
    spec = json.loads(Path(path).read_text(encoding="utf-8"))
    cases = spec.get("evals") if isinstance(spec, dict) else spec
    return {case.get("id"): [sorted(set(CLAUSE_REF.findall(e))) if isinstance(e, str) else []
                             for e in case.get("expectations") or []]
            for case in cases or [] if isinstance(case, dict)}


def shifted(day: datetime.date, offsets: str) -> datetime.date:
    """`day` moved by each offset in turn (`+9d`, `-4m`, `+1y`); a month or year step keeps the
    day of the month where the month has it, else its last day."""
    for amount, unit in re.findall(r"([+-]\d+)([dmy])", offsets):
        if unit == "d":
            day += datetime.timedelta(days=int(amount))
            continue
        months = day.year * 12 + day.month - 1 + int(amount) * (12 if unit == "y" else 1)
        year, month = divmod(months, 12)
        day = day.replace(year=year, month=month + 1,
                          day=min(day.day, calendar.monthrange(year, month + 1)[1]))
    return day


def written(day: datetime.date, form: str) -> str:
    """A date in one of DATE_FORMS: "12 October 2026", "12 October", "October 2026", "2026"."""
    return {"day month year": f"{day.day} {MONTHS[day.month - 1]} {day.year}",
            "day month": f"{day.day} {MONTHS[day.month - 1]}",
            "month year": f"{MONTHS[day.month - 1]} {day.year}",
            "year": str(day.year)}[form]


def strings_of(value) -> list[str]:
    """Every string in a case, however deep."""
    if isinstance(value, str):
        return [value]
    items = value.values() if isinstance(value, dict) else value if isinstance(value, list) else []
    return [s for item in items for s in strings_of(item)]


def date_refs(case: dict) -> list[str]:
    """Every relative-date reference in a case, whole, malformed ones included (`{{date…}}`)."""
    return [m.group(0) for text in strings_of(case) for m in re.finditer(r"\{\{date[^}]*\}\}", text)]


def anchor_of(case: dict) -> datetime.date | None:
    """The case's `date_anchor` as a date: the run date at which its references write out the
    text a run saved before run dates were recorded was sent. None when it has none."""
    value = case.get(DATE_ANCHOR)
    try:
        return datetime.date.fromisoformat(value) if isinstance(value, str) else None
    except ValueError:
        return None


def dated(case: dict, on: datetime.date | None = None) -> dict:
    """The case with every `{{date…}}` reference written out for a run on `on` — prompt, pages,
    candidate_text, expectations, every string in it. With `on` None, the case's `date_anchor`
    stands in: a run saved before run dates were recorded was sent the text its anchor gives.

    Raises ClauseError for a reference the pattern cannot read, or for references with no date
    to write them for; a case with none comes back unchanged."""
    if not date_refs(case):
        return case
    day = on or anchor_of(case)
    if day is None:
        raise ClauseError(f"eval {case.get('id')}: dates relative to the run, and no run date or "
                          f"{DATE_ANCHOR} to write them for")

    def write(value):
        if isinstance(value, str):
            text = DATE_REF.sub(lambda m: written(shifted(day, m.group(1)), m.group(2)), value)
            if DATE_OPEN in text:
                raise ClauseError(f"eval {case.get('id')}: a date reference the loader cannot read "
                                  f"({text[text.index(DATE_OPEN):][:40]!r}) — the form is "
                                  f"{{{{date±Nd/m/y:{'|'.join(DATE_FORMS)}}}}}")
            return text
        if isinstance(value, dict):
            return {k: write(v) for k, v in value.items()}
        if isinstance(value, list):
            return [write(v) for v in value]
        return value
    return write(case)


def unused_clauses(spec) -> list[str]:
    """Clause names defined but never referenced — dead text a reader would trust."""
    if not isinstance(spec, dict):
        return []
    used = set()
    for case in spec.get("evals") or []:
        if not isinstance(case, dict):
            continue
        for field in EXPANDED_FIELDS:
            value = case.get(field)
            for text in ([value] if isinstance(value, str) else value if isinstance(value, list) else []):
                if isinstance(text, str):
                    used.update(CLAUSE_REF.findall(text))
    return sorted(set(spec.get("clauses") or {}) - used)
