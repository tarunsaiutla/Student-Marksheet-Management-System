
import sqlite3
import os

DB_PATH = os.path.join("database", "student_marks.db")

def connect():
    os.makedirs("database", exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_tables():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            semester TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS marks (
            roll_no TEXT PRIMARY KEY,
            python REAL,
            java REAL,
            dbms REAL,
            mathematics REAL,
            statistics REAL,
            total REAL,
            percentage REAL,
            grade TEXT,
            result TEXT,
            FOREIGN KEY (roll_no)
            REFERENCES students(roll_no)
            ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()


def add_student(roll, name, course, semester):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO students VALUES (?, ?, ?, ?)
    """, (roll, name, course, semester))

    conn.commit()
    conn.close()


def get_students():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT s.roll_no, s.name, s.course, s.semester,
               m.total, m.percentage, m.grade, m.result
        FROM students s
        LEFT JOIN marks m ON s.roll_no = m.roll_no
        ORDER BY s.roll_no
    """)

    data = cur.fetchall()
    conn.close()
    return data


def get_student(roll):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM students WHERE roll_no = ?
    """, (roll,))

    data = cur.fetchone()
    conn.close()
    return data


def save_marks(roll, marks, total, percentage, grade, result):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT OR REPLACE INTO marks
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        roll, *marks, total, percentage, grade, result
    ))

    conn.commit()
    conn.close()


def get_marks(roll):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM marks WHERE roll_no = ?
    """, (roll,))

    data = cur.fetchone()
    conn.close()
    return data


def delete_student(roll):
    conn = connect()
    cur = conn.cursor()

    cur.execute("DELETE FROM marks WHERE roll_no = ?", (roll,))
    cur.execute("DELETE FROM students WHERE roll_no = ?", (roll,))

    deleted = cur.rowcount
    conn.commit()
    conn.close()
    return deleted
