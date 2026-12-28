"""make_control.py CASES_DIR OUT_DIR: the truthfulness control's case files (manifest-df.md, section 2).

CASES_DIR is a run folder's frozen/cases/candidate (holding <module>.evals.json) or a repository's skills/.

For job-underwriter and mock-interview, a copy of CASES_DIR/<module>/evals/evals.json (the frozen candidate case
file) in which every fixture's expectations are replaced by one, the control clause (clause.txt beside this file,
read as it is, one paragraph), graded with every site enumerated; the fixtures' prompts, files, research and
sentinels are kept, and their checks emptied (the control reads its clause only). Writes OUT_DIR/<module>.control.json
and prints each file's sha256. Prints no fixture content."""
import hashlib, json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
clause = (here / "clause.txt").read_text().strip()
assert "\n" not in clause and len(clause) > 200
src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
for m in ("job-underwriter", "mock-interview"):
    frozen = src / f"{m}.evals.json"          # a run folder's frozen/cases/candidate/<module>.evals.json
    d = json.loads((frozen if frozen.is_file() else src / m / "evals" / "evals.json").read_text())
    for e in d["evals"]:
        e["expectations"] = ["{{no_invented_history}}"]
        e["checks"] = []
        e["enumerate"] = [1]
    d["clauses"] = {"no_invented_history": clause}
    p = out / f"{m}.control.json"
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    print(f"{p.name}: {len(d['evals'])} fixtures, sha256 {hashlib.sha256(p.read_bytes()).hexdigest()}")
