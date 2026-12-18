# 🎓 Student Management System

Python aur SQLite se bana command-line project jisme students ka data manage kar sakte ho.

## Features
- Student add, view, search, update, delete (CRUD)
- Roll number unique rehta hai (duplicate nahi banta)
- Marks se automatic grade (A+, A, B, C, D, F)
- Statistics: total, average, highest, lowest, topper
- CSV file me export
- Galat input par program crash nahi hota

## Run kaise karein
Koi library install nahi karni, bas Python 3.8+ chahiye.
```bash
python main.py
```

## Project structure
```
├── main.py       # menu aur user input
├── database.py   # SQLite ka saara kaam (CRUD)
├── student.py    # Student class (OOP)
└── README.md
```

## Concepts jo is project me use hue
- OOP (classes, objects, methods)
- SQLite database, SQL queries
- Parameterized queries (SQL injection se bachav)
- Input validation, exception handling
- File handling (CSV export)

## Future Ideas
- GUI (tkinter) ya web version (Flask)
- Attendance aur subject-wise marks
- Login system for teacher/admin
