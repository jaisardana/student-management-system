"""Student Management System - Menu wala program."""

from database import StudentDatabase
from student import Student

HEADER = (f"{'Roll No':<8} {'Name':<20} {'Age':<5} "
          f"{'Course':<15} {'Marks':<8} Grade")


# ---------- Input helpers (galat input se program crash na ho) ----------
def ask_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ! Ye khaali nahi ho sakta.")


def ask_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
            print(f"  ! {low} se {high} ke beech number daalo.")
        except ValueError:
            print("  ! Sirf number daalo.")


def ask_float(prompt, low, high):
    while True:
        try:
            value = float(input(prompt))
            if low <= value <= high:
                return value
            print(f"  ! {low} se {high} ke beech number daalo.")
        except ValueError:
            print("  ! Sirf number daalo.")


def print_students(students):
    if not students:
        print("\nKoi student nahi mila.")
        return
    print("\n" + HEADER)
    print("-" * len(HEADER))
    for s in students:
        print(s)


# ---------- Menu ke kaam ----------
def add_student(db):
    print("\n--- Naya Student Add Karo ---")
    roll_no = ask_text("Roll No: ")
    name = ask_text("Naam: ")
    age = ask_int("Age (5-100): ", 5, 100)
    course = ask_text("Course: ")
    marks = ask_float("Marks % (0-100): ", 0, 100)
    try:
        db.add_student(Student(roll_no, name, age, course, marks))
        print("Student add ho gaya!")
    except ValueError as e:
        print(f"Error: {e}")


def view_all(db):
    print_students(db.get_all())


def search_student(db):
    print("\n1. Roll No se   2. Naam se")
    choice = input("Choice: ").strip()
    if choice == "1":
        s = db.get_by_roll(ask_text("Roll No: "))
        print_students([s] if s else [])
    elif choice == "2":
        print_students(db.search_by_name(ask_text("Naam (ya uska hissa): ")))
    else:
        print("Galat choice.")


def update_student(db):
    roll_no = ask_text("\nKis Roll No ko update karna hai: ")
    s = db.get_by_roll(roll_no)
    if not s:
        print("Ye roll number nahi mila.")
        return
    print_students([s])
    print("\nKya update karna hai?  1.Naam  2.Age  3.Course  4.Marks")
    choice = input("Choice: ").strip()
    if choice == "1":
        db.update_student(roll_no, name=ask_text("Naya naam: "))
    elif choice == "2":
        db.update_student(roll_no, age=ask_int("Nayi age: ", 5, 100))
    elif choice == "3":
        db.update_student(roll_no, course=ask_text("Naya course: "))
    elif choice == "4":
        db.update_student(roll_no, marks=ask_float("Naye marks: ", 0, 100))
    else:
        print("Galat choice.")
        return
    print("Update ho gaya!")


def delete_student(db):
    roll_no = ask_text("\nKis Roll No ko delete karna hai: ")
    s = db.get_by_roll(roll_no)
    if not s:
        print("Ye roll number nahi mila.")
        return
    print_students([s])
    if input("Pakka delete karna hai? (y/n): ").strip().lower() == "y":
        db.delete_student(roll_no)
        print("Delete ho gaya.")
    else:
        print("Cancel kar diya.")


def show_stats(db):
    stats = db.get_stats()
    if stats["total"] == 0:
        print("\nAbhi koi data nahi hai.")
        return
    top = db.topper()
    print("\n--- Statistics ---")
    print(f"Total students : {stats['total']}")
    print(f"Average marks  : {stats['avg_marks']:.2f}")
    print(f"Highest marks  : {stats['top']}")
    print(f"Lowest marks   : {stats['low']}")
    print(f"Topper         : {top.name} ({top.marks})")


def export_csv(db):
    count = db.export_csv()
    print(f"\n{count} students 'students_export.csv' me save ho gaye.")


MENU = """
===== STUDENT MANAGEMENT SYSTEM =====
1. Student add karo
2. Saare students dekho
3. Student search karo
4. Student update karo
5. Student delete karo
6. Statistics dekho
7. CSV me export karo
0. Exit
"""


def main():
    db = StudentDatabase()
    actions = {
        "1": add_student, "2": view_all, "3": search_student,
        "4": update_student, "5": delete_student,
        "6": show_stats, "7": export_csv,
    }
    try:
        while True:
            print(MENU)
            choice = input("Apni choice daalo: ").strip()
            if choice == "0":
                print("Bye!")
                break
            action = actions.get(choice)
            if action:
                action(db)
            else:
                print("Galat choice, dobara try karo.")
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
    finally:
        db.close()


if __name__ == "__main__":
    main()
