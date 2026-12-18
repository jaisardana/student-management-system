"""Student class: ek student ka data aur uske kaam (OOP)."""


class Student:
    def __init__(self, roll_no, name, age, course, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def grade(self):
        """Marks (percentage) ke hisaab se grade return karta hai."""
        if self.marks >= 90:
            return "A+"
        if self.marks >= 80:
            return "A"
        if self.marks >= 70:
            return "B"
        if self.marks >= 60:
            return "C"
        if self.marks >= 40:
            return "D"
        return "F"

    def __str__(self):
        return (f"{self.roll_no:<8} {self.name:<20} {self.age:<5} "
                f"{self.course:<15} {self.marks:<8.2f} {self.grade()}")
