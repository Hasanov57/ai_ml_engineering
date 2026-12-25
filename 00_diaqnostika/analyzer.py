"""26-27 dekabr: TransactionAnalyzer. Pandas yoxdur, yalnız standart kitabxana.

Metod adlarını dəyişmə: yoxla.py və sql_yukle.py onları çağırır.
"""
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
        raise NotImplementedError

    def clean(self):
        """TAPSIRIQ.md qaydaları ilə təmizlə.

        self.customers, self.transactions, self.duplicates, self.invalid doldurulur.
        date 'YYYY-MM-DD' mətnidir, amount float-dır.
        """
        raise NotImplementedError

    def by_category(self):
        """{kateqoriya: xalis məbləğ}"""
        raise NotImplementedError

    def top_customers(self, n=5):
        """[(customer_id, xalis məbləğ), ...] böyükdən kiçiyə"""
        raise NotImplementedError

    def by_month(self):
        """{'YYYY-MM': xalis məbləğ}"""
        raise NotImplementedError


if __name__ == "__main__":
    a = TransactionAnalyzer(DATA / "customers.csv", DATA / "transactions.csv")
    a.load()
    a.clean()
    print("Xam sətir:", len(a.raw))
    print("Təkrar:", a.duplicates, "| Yararsız:", a.invalid, "| Təmiz:", len(a.transactions))
    print("Kateqoriya:", a.by_category())
    print("Top 5:", a.top_customers())
    print("Ay:", a.by_month())
