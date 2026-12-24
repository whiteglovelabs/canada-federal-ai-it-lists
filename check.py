"""Each list reads as a table, and its English and French files hold the same number of rows and columns."""
import csv
import pathlib
import sys

wrong = []
lists = sorted(pathlib.Path(__file__).parent.glob("*-en.csv"))
if not lists:
    wrong.append("no list found")
for en in lists:
    shape = {}
    for path in (en, en.with_name(en.name.replace("-en.csv", "-fr.csv"))):
        if not path.exists():
            wrong.append(f"{path.name}: missing")
            continue
        with path.open(encoding="utf-8-sig", newline="") as file:
            rows = list(csv.reader(file, strict=True))
        shape[path.name] = (len(rows), len(rows[0]) if rows else 0)
        wrong += [f"{path.name}: row {i} has {len(row)} columns, not {len(rows[0])}" for i, row in enumerate(rows, 1) if len(row) != len(rows[0])]
        if len(rows) < 2:
            wrong.append(f"{path.name}: no rows")
    print(shape)
    if len(set(shape.values())) > 1:
        wrong.append(f"{en.name}: the two languages differ: {shape}")
print("\n".join(wrong))
sys.exit(bool(wrong))
