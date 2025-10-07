class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
            and 1 <= grade <= 10
        ):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Ошибка"

    def __str__(self):
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        avg_grade = sum(all_grades) / len(all_grades) if all_grades else 0
        courses_in_progress_str = ", ".join(self.courses_in_progress)
        if self.finished_courses:
            finished_courses = ", ".join(self.finished_courses)
        else:
            finished_courses = "Завершенных курсов нет"
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
            f"Курсы в процессе изучения: {courses_in_progress_str}\n"
            f"Завершенные курсы: {finished_courses}"
        )

    def get_average_grade(self):
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        avg_grade = self.get_average_grade()
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка: {avg_grade:.1f}"
        )

    def get_average_grade(self):
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"

    def __str__(self):
        return f"Имя: {self.name}\n" f"Фамилия: {self.surname}"


def avg_hw_grade(students, course):
    grades = [grade for student in students for grade in student.grades.get(course, [])]
    return sum(grades) / len(grades) if grades else 0


def avg_lecture_grade(lecturers, course):
    grades = [
        grade for lecturer in lecturers for grade in lecturer.grades.get(course, [])
    ]
    return sum(grades) / len(grades) if grades else 0


student_1 = Student("Кирилл", "Гмыря", "М")
student_2 = Student("Кристина", "Смирнова", "Ж")

lecturer_1 = Lecturer("Тимур", "Анвардинов")
lecturer_2 = Lecturer("Марина", "Иванова")

reviewer_1 = Reviewer("Александр", "Бардин")
reviewer_2 = Reviewer("Анжелика", "Чайкина")

student_1.courses_in_progress = ["Python", "Java"]
student_2.courses_in_progress = ["Python", "C++"]

student_1.finished_courses = ["Git"]
student_2.finished_courses = []

lecturer_1.courses_attached = ["Python", "Java"]
lecturer_2.courses_attached = ["Python", "C++"]

reviewer_1.courses_attached = ["Python", "Java"]
reviewer_2.courses_attached = ["C++"]

reviewer_1.rate_hw(student_1, "Python", 9)
reviewer_1.rate_hw(student_1, "Java", 10)
reviewer_1.rate_hw(student_2, "Python", 7)
reviewer_2.rate_hw(student_2, "C++", 8)

student_1.rate_lecture(lecturer_1, "Python", 9)
student_1.rate_lecture(lecturer_1, "Java", 10)
student_2.rate_lecture(lecturer_2, "Python", 8)
student_2.rate_lecture(lecturer_2, "C++", 9)

print("=== Студенты===")
print(student_1)
print(student_2)
print("=== Лекторы===")
print(lecturer_1)
print(lecturer_2)
print("=== Эксперты==")
print(reviewer_1)
print(reviewer_2)

print("\n=== Сравнение ===")
print(f"student_1 > student_2: {student_1 > student_2}")
print(f"student_1 < student_2: {student_1 < student_2}")
print(f"student_1 == student_2: {student_1 == student_2}")

print("\n=== Средние оценки ===")
students = [student_1, student_2]
lecturers = [lecturer_1, lecturer_2]
print(f"Средняя оценка за ДЗ по Python: {avg_hw_grade(students, 'Python'):.1f}")
print(f"Средняя за лекции по Python: {avg_lecture_grade(lecturers, 'Python'):.1f}")
