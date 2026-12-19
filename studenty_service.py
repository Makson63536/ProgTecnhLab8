"""Повышенное задание 10: слой сервисов и пример его работы."""
from studenty_data import StudentRepository


class StudentService:
    def __init__(self, repository):
        self.repository = repository

    def add_student(self, name, grade):
        name = name.strip()
        if not name:
            raise ValueError("Имя не должно быть пустым")
        if not isinstance(grade, int) or isinstance(grade, bool) or not 2 <= grade <= 5:
            raise ValueError("Оценка должна быть целым числом от 2 до 5")
        self.repository.add(name, grade)

    def list_students(self):
        return self.repository.get_all()


def main():
    service = StudentService(StudentRepository())
    service.add_student("Анна", 5)
    service.add_student("Иван", 4)
    print("Список студентов:")
    for student in service.list_students():
        print(f"{student['name']}: {student['grade']}")


if __name__ == "__main__":
    main()
