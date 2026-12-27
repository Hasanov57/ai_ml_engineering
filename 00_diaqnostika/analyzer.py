"""26-27 dekabr: TransactionAnalyzer. Pandas yoxdur, yalnız standart kitabxana.

Metod adlarını dəyişmə: yoxla.py və sql_yukle.py onları çağırır.
"""
import csv
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).parent / "data"


class TransactionAnalyzer:
    def __init__(self, customers_path, transactions_path):
        self.customers_path = customers_path
        self.transactions_path = transactions_path
        self.raw = []           # transactions.csv faylının bütün sətirləri, lüğət kimi
        self.customers = []     # təmiz müştərilər: customer_id, full_name, city, signup_date
        self.transactions = []  # təmiz əməliyyatlar: transaction_id, customer_id, date, category, amount
        self.duplicates = 0     # atılan təkrar sətirlər
        self.invalid = 0        # məbləği oxunmayan sətirlər

    def load(self):
        """Hər iki faylı oxu, self.raw və self.customers doldur."""
        # DictReader sütun adlarını açar kimi saxlayan lüğətlər qaytarır.
        with open(self.customers_path, encoding="utf-8") as f:
            self.customers = list(csv.DictReader(f))

        with open(self.transactions_path, encoding="utf-8") as f:
            self.raw = list(csv.DictReader(f))

    def clean(self):
        """TAPSIRIQ.md qaydaları ilə təmizlə.

        self.customers, self.transactions, self.duplicates, self.invalid doldurulur.
        date 'YYYY-MM-DD' mətnidir, amount float-dır.
        """
        # Şəhərlərdə kənar boşluqları sil və ilk hərfi böyük yaz.
        for customer in self.customers:
            customer["city"] = customer["city"].strip().capitalize()

        # clean() yenidən çağırılanda əvvəlki nəticələr təkrarlanmasın.
        self.transactions = []
        self.duplicates = 0
        self.invalid = 0
        seen_ids = set()

        for row in self.raw:
            transaction_id = row["transaction_id"]
            if transaction_id in seen_ids:
                self.duplicates += 1
                continue
            seen_ids.add(transaction_id)

            # Valyuta yazısını və minlik vergülünü sil, sonra float-a çevir.
            amount_text = row["amount"].replace("AZN", "").replace(",", "").strip()
            try:
                amount = float(amount_text)
            except ValueError:
                self.invalid += 1
                continue

            # Hər iki tarix yazılışını eyni YYYY-MM-DD formasına sal.
            date_text = row["date"].strip()
            date_format = "%d.%m.%Y" if "." in date_text else "%Y-%m-%d"
            clean_date = datetime.strptime(date_text, date_format).strftime("%Y-%m-%d")
            category = row["category"].strip().capitalize()

            # Xam sətri dəyişmədən təmiz dəyərlərlə yeni lüğət əlavə et.
            self.transactions.append({
                **row,
                "date": clean_date,
                "category": category,
                "amount": amount,
            })

    def by_category(self):
        """{kateqoriya: xalis məbləğ}"""
        totals = {}
        for row in self.transactions:
            category = row["category"]
            totals[category] = totals.get(category, 0.0) + row["amount"]
        return totals

    def top_customers(self, n=5):
        """[(customer_id, xalis məbləğ), ...] böyükdən kiçiyə"""
        totals = {}
        for row in self.transactions:
            customer_id = row["customer_id"]
            totals[customer_id] = totals.get(customer_id, 0.0) + row["amount"]
        ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
        return ranked[:n]

    def by_month(self):
        """{'YYYY-MM': xalis məbləğ}"""
        totals = {}
        for row in self.transactions:
            month = row["date"][:7]
            totals[month] = totals.get(month, 0.0) + row["amount"]
        return totals


if __name__ == "__main__":
    a = TransactionAnalyzer(DATA / "customers.csv", DATA / "transactions.csv")
    a.load()
    a.clean()
    print("Xam sətir:", len(a.raw))
    print("Təkrar:", a.duplicates, "| Yararsız:", a.invalid, "| Təmiz:", len(a.transactions))
    print("Kateqoriya:", a.by_category())
    print("Top 5:", a.top_customers())
    print("Ay:", a.by_month())
