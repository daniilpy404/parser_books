import psycopg2
from config import DB_CONFIG

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id SERIAL PRIMARY KEY,
        title TEXT,
        genre TEXT,
        price TEXT,
        link TEXT
    )
    """)

    conn.commit()
    cur.close()
    conn.close()

def insert_book(data):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO books (title, genre, price, link) VALUES (%s, %s, %s, %s)",
        data
    )

    conn.commit()
    cur.close()
    conn.close()