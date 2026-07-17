import sqlite3
import os
import hashlib

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'database', 'app.db')

def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Students
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password_hash TEXT,
        full_name TEXT
    )
    ''')

    # ScreenTime (Total device usage per day)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS ScreenTime (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        date DATE,
        duration_minutes INTEGER,
        FOREIGN KEY(student_id) REFERENCES Students(id),
        UNIQUE(student_id, date)
    )
    ''')

    # SocialMediaUsage (Specific app usage per day)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS SocialMediaUsage (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        date DATE,
        app_name TEXT,
        duration_minutes INTEGER,
        FOREIGN KEY(student_id) REFERENCES Students(id),
        UNIQUE(student_id, date, app_name)
    )
    ''')

    # SleepData
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS SleepData (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        date DATE,
        sleep_time TEXT,
        wake_time TEXT,
        duration_hours REAL,
        FOREIGN KEY(student_id) REFERENCES Students(id),
        UNIQUE(student_id, date)
    )
    ''')

    # CGPA
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS CGPA (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        semester INTEGER,
        gpa REAL,
        FOREIGN KEY(student_id) REFERENCES Students(id),
        UNIQUE(student_id, semester)
    )
    ''')
    
    # Recommendations cache or Reports can be added if needed, but we can compute them on the fly.
    
    conn.commit()
    conn.close()

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

if __name__ == "__main__":
    init_db()
    print("Database initialized.")
