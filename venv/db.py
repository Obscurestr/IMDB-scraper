import sqlite3

DB_NAME = "movies.db"

def connect_db():
    return sqlite3.connect(DB_NAME)

def setup_db():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Movies (
            movie_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT,
            release_year INTEGER,
            rating REAL,
            description TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_movie(movie):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Movies (title, release_year, rating, genre, description)
        VALUES (?, ?, ?, ?, ?)
    """, (
        movie.get("title"),
        movie.get("year"),
        movie.get("rating"),
        movie.get("genre"),
        movie.get("description")
    ))
    conn.commit()
    conn.close()