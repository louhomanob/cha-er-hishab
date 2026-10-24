import csv

with open("cha.csv") as f:
    rows = list(csv.DictReader(f))
print(sum(int(r["cups"]) for r in rows), "cups,", sum(int(r["taka"]) for r in rows), "taka")
