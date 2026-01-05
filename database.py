import sqlite3

DB_NAME = "patient_zeroverse.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS doctors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS diseases (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL CHECK(age BETWEEN 0 AND 140),
        doctor_id INTEGER,
        disease_id INTEGER,
        FOREIGN KEY (doctor_id) REFERENCES doctors(id),
        FOREIGN KEY (disease_id) REFERENCES diseases(id)
    )
    """)

    conn.commit()
    conn.close()

init_db()
