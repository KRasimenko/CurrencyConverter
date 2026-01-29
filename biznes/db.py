import sqlite3

DB_NAME = "rates.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS rates (
        currency TEXT PRIMARY KEY,
        rate REAL,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_rates(rates, time):
    conn = get_connection()
    cur = conn.cursor()

    for name, rate in rates.items():
        cur.execute("""
        INSERT OR REPLACE INTO rates(currency, rate, updated_at)
        VALUES (?, ?, ?)
        """, (name, rate, time))

    conn.commit()
    conn.close()


def get_rate(currency):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT rate FROM rates WHERE currency=?", (currency,))
    row = cur.fetchone()

    conn.close()
    return row[0] if row else None


def get_last_update_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT updated_at FROM rates LIMIT 1")
    row = cur.fetchone()

    conn.close()
    return row[0] if row else None
