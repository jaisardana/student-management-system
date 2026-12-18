"""Database ka saara kaam yahan hota hai (SQLite + CRUD)."""

import csv
import sqlite3

from student import Student

# Sirf in columns ko update karne ki ijaazat hai (security ke liye)
UPDATABLE_FIELDS = {"name", "age", "course", "marks"}


class StudentDatabase:
    def __init__(self, db_name="students.db"):
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row  # column naam se data milega
        self._create_table()

    def _create_table(self):
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                roll_no TEXT    NOT NULL UNIQUE,
                name    TEXT    NOT NULL,
                age     INTEGER NOT NULL,
                course  TEXT    NOT NULL,
                marks   REAL    NOT NULL
            )
            """
        )
        self.conn.commit()

    @staticmethod
    def _row_to_student(row):
        return Student(row["roll_no"], row["name"], row["age"],
                       row["course"], row["marks"])

    # ---------- CREATE ----------
    def add_student(self, student):
        try:
            self.conn.execute(
                "INSERT INTO students (roll_no, name, age, course, marks) "
                "VALUES (?, ?, ?, ?, ?)",
                (student.roll_no, student.name, student.age,
                 student.course, student.marks),
            )
            self.conn.commit()
        except sqlite3.IntegrityError:
            raise ValueError(f"Roll number '{student.roll_no}' pehle se maujood hai.")

    # ---------- READ ----------
    def get_all(self):
        rows = self.conn.execute("SELECT * FROM students ORDER BY roll_no").fetchall()
        return [self._row_to_student(r) for r in rows]

    def get_by_roll(self, roll_no):
        row = self.conn.execute(
            "SELECT * FROM students WHERE roll_no = ?", (roll_no,)
        ).fetchone()
        return self._row_to_student(row) if row else None

    def search_by_name(self, text):
        rows = self.conn.execute(
            "SELECT * FROM students WHERE name LIKE ? ORDER BY name",
            (f"%{text}%",),
        ).fetchall()
        return [self._row_to_student(r) for r in rows]

    # ---------- UPDATE ----------
    def update_student(self, roll_no, **fields):
        """Example: update_student('101', name='Rahul', marks=88)"""
        fields = {k: v for k, v in fields.items() if k in UPDATABLE_FIELDS}
        if not fields:
            return False
        set_clause = ", ".join(f"{col} = ?" for col in fields)
        values = list(fields.values()) + [roll_no]
        cur = self.conn.execute(
            f"UPDATE students SET {set_clause} WHERE roll_no = ?", values
        )
        self.conn.commit()
        return cur.rowcount > 0

    # ---------- DELETE ----------
    def delete_student(self, roll_no):
        cur = self.conn.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
        self.conn.commit()
        return cur.rowcount > 0

    # ---------- EXTRA ----------
    def get_stats(self):
        row = self.conn.execute(
            "SELECT COUNT(*) AS total, AVG(marks) AS avg_marks, "
            "MAX(marks) AS top, MIN(marks) AS low FROM students"
        ).fetchone()
        return dict(row)

    def topper(self):
        row = self.conn.execute(
            "SELECT * FROM students ORDER BY marks DESC LIMIT 1"
        ).fetchone()
        return self._row_to_student(row) if row else None

    def export_csv(self, filename="students_export.csv"):
        students = self.get_all()
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Roll No", "Name", "Age", "Course", "Marks", "Grade"])
            for s in students:
                writer.writerow([s.roll_no, s.name, s.age, s.course, s.marks, s.grade()])
        return len(students)

    def close(self):
        self.conn.close()
