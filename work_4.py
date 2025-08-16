
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def get_average_grade(self):     # Вычисляем среднюю оценку студента
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0               

    def __str__(self):
        in_progress = ', '.join(self.courses_in_progress) or "Нет"
        finished = ', '.join(self.finished_courses) or "Нет"
        return (f'Имя: {self.name}\nФамилия: {self.surname}\n'
                f'Средняя оценка за домашнее задание: {self.get_average_grade()}\n'
                f'Курсы в процессе изучения: {in_progress}\n'
                f'Завершенные курсы: {finished}')
      
    def __eq__(self, other):
        return self.get_average_grade() == other.get_average_grade()
    
    def __gt__(self, other):
        return self.get_average_grade() > other.get_average_grade()
    
    
class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

      
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []
        self.grades = {}

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else: 
                student.grades[course] = [grade]
        else:
            return 'Ошибка'           

    def get_average_grade(self):
        all_grades = []
        for courses_grades in self.grades.values():
            all_grades.extend(courses_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0   

    def __str__(self):
        return super().__str__() + f'\nСредняя оценка за лекции: {self.get_average_grade()}'        
         
    def __eq__(self, other):
        return self.get_average_grade() == other.get_average_grade()
    
    def __gt__(self, other):
        return self.get_average_grade() > other.get_average_grade()
       
    
class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []
        
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else: 
                student.grades[course] = [grade]
        else:
            return 'Ошибка'   
            
def average_homework_grade(students, course):
    total_sum = 0
    count = 0
    for student in students:
        if course in student.grades:
            course_grades = student.grades[course]
            total_sum += sum(course_grades)
            count += len(course_grades)
    return total_sum / count if count > 0 else 0

def average_lecture_grade(lecturers, course):
    total_sum = 0
    count = 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            course_grades = lecturer.grades[course]
            total_sum += sum(course_grades)
            count += len(course_grades)
    return total_sum / count if count > 0 else 0    
    
lecturer_1 = Lecturer('Иван', 'Иванов')
lecturer_2 = Lecturer('Семен', 'Сеченов')
reviewer_1 = Reviewer('Пётр', 'Петров')
reviewer_2 = Reviewer('Ирина', 'Ромашина')
student_1 = Student('Алёхина', 'Ольга', 'Ж')
student_2 = Student('Николай', 'Сидоров', 'M')
 
student_1.courses_in_progress += ['Python', 'Git']
student_2.courses_in_progress += ['Python', 'Git']
student_1.add_courses('ВВедение в программирование')
student_2.add_courses('ВВедение в программирование')

lecturer_1.courses_attached += ['Python', 'C++']
lecturer_2.courses_attached += ['Git']
reviewer_1.courses_attached += ['Python']
reviewer_2.courses_attached += ['Git']

student_1.rate_lecture(lecturer_1, 'Python',9)
student_1.rate_lecture(lecturer_1, 'Python', 8)
student_1.rate_lecture(lecturer_1, 'Python', 10)

student_2.rate_lecture(lecturer_1, 'Python', 10)
student_2.rate_lecture(lecturer_1, 'Python', 9)
student_2.rate_lecture(lecturer_1, 'Python', 8)

student_1.rate_lecture(lecturer_2, 'Git', 9)
student_1.rate_lecture(lecturer_2, 'Git', 10)
student_1.rate_lecture(lecturer_2, 'Git', 10)

student_2.rate_lecture(lecturer_2, 'Git', 9)
student_2.rate_lecture(lecturer_2, 'Git', 9)
student_2.rate_lecture(lecturer_2, 'Git', 10)

lecturer_1.rate_hw(student_1, 'Python', 9)
lecturer_1.rate_hw(student_1, 'Python', 8)
lecturer_1.rate_hw(student_1, 'Python', 7)

lecturer_1.rate_hw(student_2, 'Python', 8)
lecturer_1.rate_hw(student_2, 'Python', 9)
lecturer_1.rate_hw(student_2, 'Python', 6)

lecturer_2.rate_hw(student_1, 'Git', 5)
lecturer_2.rate_hw(student_1, 'Git', 5)
lecturer_2.rate_hw(student_1, 'Git', 6)

lecturer_2.rate_hw(student_2, 'Git', 5)
lecturer_2.rate_hw(student_2, 'Git', 8)
lecturer_2.rate_hw(student_2, 'Git', 7)

print("Студенты:")
print(student_1)
print()
print(student_2)
print("\nЛекторы:")
print(lecturer_1)
print()
print(lecturer_2)
print("\nРевьюеры:")
print(reviewer_1)
print()
print(reviewer_2)

print(student_1 == student_2)
print(student_1 > student_2)
print(student_1 < student_2)

print(lecturer_1 == lecturer_2)
print(lecturer_1 > lecturer_2)
print(lecturer_1 < lecturer_2)

# Расчет средней оценки за домашние задания по курсу Python
students_list = [student_1, student_2]
python_avg_hw = average_homework_grade(students_list, 'Python')
print(f"Средняя оценка за домашние задания по курсу Python: {python_avg_hw:.1f}")

# Расчет средней оценки за лекции по курсу Python
lecturers_list = [lecturer_1, lecturer_2]
python_avg_lecture = average_lecture_grade(lecturers_list, 'Python')
print(f"Средняя оценка за лекции по курсу Python: {python_avg_lecture:.1f}")

# Расчет средней оценки за домашние задания по курсу Git
git_avg_hw = average_homework_grade(students_list, 'Git')
print(f"Средняя оценка за домашние задания по курсу Git: {git_avg_hw:.1f}")

# Расчет средней оценки за лекции по курсу Git
git_avg_lecture = average_lecture_grade(lecturers_list, 'Git')
print(f"Средняя оценка за лекции по курсу Git: {git_avg_lecture:.1f}")