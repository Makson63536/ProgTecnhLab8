"""Повышенное задание 10: слой данных — хранение записей в памяти."""


class StudentRepository:
    def __init__(self):
        self.students = []

    def add(self, name, grade):
        self.students.append({"name": name, "grade": grade})

    def get_all(self):
        return self.students.copy()
