"""Nəticənin öz daxilində uyğunluğunu yoxlayır. Düzgün cavabı demir.

Hamısı OK olsa da cavab səhv ola bilər, amma SƏHV varsa, dəqiq səhvdir.
"""
import re

from analyzer import DATA, TransactionAnalyzer

a = TransactionAnalyzer(DATA / "customers.csv", DATA / "transactions.csv")
a.load()
a.clean()

t = a.transactions
cemi = sum(x["amount"] for x in t)
kat, ay, top = a.by_category(), a.by_month(), a.top_customers()

yoxlamalar = {
    "xam = təkrar + yararsız + təmiz": len(a.raw) == a.duplicates + a.invalid + len(t),
    "transaction_id təkrarlanmır": len({x["transaction_id"] for x in t}) == len(t),
    "bütün məbləğlər float-dır": all(isinstance(x["amount"], float) for x in t),
    "qaytarmalar itməyib": any(x["amount"] < 0 for x in t),
    "tarix formatı vahiddir": all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", x["date"]) for x in t),
    "5 kateqoriya var": len(kat) == 5,
    "5 şəhər var": len({c["city"] for c in a.customers}) == 5,
    "kateqoriya cəmi = ümumi cəm": abs(sum(kat.values()) - cemi) < 0.05,
    "ay cəmi = ümumi cəm": abs(sum(ay.values()) - cemi) < 0.05,
    "top 5 düzgün sıralanıb": len(top) == 5 and [v for _, v in top] == sorted((v for _, v in top), reverse=True),
}
for ad, ok in yoxlamalar.items():
    print("OK    " if ok else "SƏHV  ", ad, sep="")
print(f"\n{sum(yoxlamalar.values())}/{len(yoxlamalar)}")
