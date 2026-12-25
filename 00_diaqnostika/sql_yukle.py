"""Təmiz datanı diaqnostika.db faylına yükləyir. Əvvəl analyzer.py işləməlidir.

python sql_yukle.py          bazanı qurur
python sql_yukle.py sorgu    sorgular.sql faylındakı sorğuları işə salır
"""
import sqlite3
import sys
from pathlib import Path

from analyzer import DATA, TransactionAnalyzer

QOVLUQ = Path(__file__).parent
DB = QOVLUQ / "diaqnostika.db"


def qur():
    a = TransactionAnalyzer(DATA / "customers.csv", DATA / "transactions.csv")
    a.load()
    a.clean()
    con = sqlite3.connect(DB)
    con.executescript("""
        DROP TABLE IF EXISTS customers;
        DROP TABLE IF EXISTS transactions;
        CREATE TABLE customers (customer_id TEXT PRIMARY KEY, full_name TEXT, city TEXT, signup_date TEXT);
        CREATE TABLE transactions (transaction_id TEXT PRIMARY KEY, customer_id TEXT, date TEXT, category TEXT, amount REAL);
    """)
    con.executemany("INSERT INTO customers VALUES (:customer_id, :full_name, :city, :signup_date)", a.customers)
    con.executemany("INSERT INTO transactions VALUES (:transaction_id, :customer_id, :date, :category, :amount)", a.transactions)
    con.commit()
    con.close()
    print("Hazırdır:", len(a.customers), "müştəri,", len(a.transactions), "əməliyyat")


def sorgula():
    con = sqlite3.connect(DB)
    metn = (QOVLUQ / "sorgular.sql").read_text(encoding="utf-8")
    kod = "\n".join(s for s in metn.splitlines() if not s.strip().startswith("--"))
    for i, sorgu in enumerate((s for s in kod.split(";") if s.strip()), 1):
        print(f"\n--- Sorğu {i}")
        try:
            cur = con.execute(sorgu)
            print([d[0] for d in cur.description or []])
            for setir in cur.fetchall():
                print(setir)
        except sqlite3.Error as xeta:
            print("Xəta:", xeta)
    con.close()


if __name__ == "__main__":
    sorgula() if sys.argv[1:] == ["sorgu"] else qur()
