import csv
from pathlib import Path

DATA = Path(__file__).parent / "data"

with open(DATA / "transactions.csv", encoding="utf-8") as f:
    emeliyyatlar = list(csv.DictReader(f))

ferqli_id_sayi = len(set(e["transaction_id"] for e in emeliyyatlar))
print("Eynidirmi?", len(emeliyyatlar) == ferqli_id_sayi)

for emeliyyat in emeliyyatlar:
    mebleg = emeliyyat["amount"]
    try:
        float(mebleg)
    except ValueError:
        print("float-a cevrilmir:", emeliyyat["transaction_id"], mebleg)