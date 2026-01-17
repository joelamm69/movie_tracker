import sqlite3
from datetime import datetime

DB_NAME = "movies.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            rating INTEGER NOT NULL,
            review TEXT,
            date_watched DATE NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def add_movie(title, rating, review, date_watched):
    conn = get_db_connection()
    conn.execute('INSERT INTO movies (title, rating, review, date_watched) VALUES (?, ?, ?, ?)',
                 (title, rating, review, date_watched))
    conn.commit()
    conn.close()

def get_all_movies():
    conn = get_db_connection()
    movies = conn.execute('SELECT * FROM movies ORDER BY date_watched DESC').fetchall()
    conn.close()
    return movies

def delete_movie(movie_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM movies WHERE id = ?', (movie_id,))
    conn.commit()
    conn.close()
