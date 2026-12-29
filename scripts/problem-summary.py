"""
Starter learning template: summarise the problem management register CSV.
Sample / demo only — test before any real use.
"""
import csv, collections, pathlib

path = pathlib.Path(__file__).resolve().parent.parent / "problem-management-template.csv"
rows = list(csv.DictReader(open(path, newline="")))
print(f"Total problem records: {len(rows)}")
for cat, n in collections.Counter(r["category"] for r in rows).most_common():
    print(f"{cat}: {n}")
for st, n in collections.Counter(r["status"] for r in rows).most_common():
    print(f"Status {st}: {n}")
for rc, n in collections.Counter(r["root_cause_status"] for r in rows).most_common():
    print(f"Root cause {rc}: {n}")
