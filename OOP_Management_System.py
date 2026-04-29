
#a
class Person:
    def __init__(self, name, age, ida):
        self.name = name
        self.age = age
        self.ida = ida

    def __str__(self):
        return f'Person[Full Name: {self.name}, Age: {self.age}, ID: {self.ida}]'


#b
class Student(Person):
    def __init__(self, name, age, ida, course):
        super().__init__(name, age, ida)
        self.course = course
        self.enrolled_courses = []

    def enroll_course(self, course):
        if len(self.enrolled_courses) < course.max_space:
            course.add_student(self)
            self.enrolled_courses.append(course)
            print(f'{self.name} is enrolled in {course.name}')
        else:
            print("You cannot enroll in this course because it is full")

    def drop_course(self, course):
        if course in self.enrolled_courses:
            course.remove_student(self)
            self.enrolled_courses.remove(course)
            print(f'{self.name} has dropped {course.name}.')

    def __str__(self):
        courses = ", ".join(course.name for course in self.enrolled_courses)
        return f'Student[Name: {self.name}, Course: {self.course}, Enrolled Courses: [{courses}]]'


# c
class Professor(Person):
    def __init__(self, name, age, ida, department):
        super().__init__(name, age, ida)
        self.department = department
        self.courses_taught = []

    def assign_course(self, course):
        self.courses_taught.append(course)
        course.professor = self
        print(f'{self.name} is lecturing {course.name}.')

    def __str__(self):
        courses = ", ".join(course.name for course in self.courses_taught)
        return f'Professor[Name: {self.name}, Department: {self.department}, Courses Lectured: [{courses}]]'


# d
class Course:
    def __init__(self, course_id, name, max_space):
        self.course_id = course_id
        self.name = name
        self.max_space = max_space
        self.professor = None
        self.enrolled_students = []

    def add_student(self, student):
        if len(self.enrolled_students) < self.max_space:
            self.enrolled_students.append(student)
            print(f'{student.name} has been added to {self.name}.')
        else:
            print(f'{self.name} is at full capacity.')

    def remove_student(self, student):
        if student in self.enrolled_students:
            self.enrolled_students.remove(student)
            print(f'{student.name} has been removed from {self.name}.')

    def __str__(self):
        professor_name = self.professor.name if self.professor else "None"
        students = ", ".join(student.name for student in self.enrolled_students)
        return f'Course[Code: {self.course_id}, Name: {self.name}, Professor: {professor_name}, Enrolled Students: [{students}]]'


#e
class University:
    def __init__(self, name):
        self.name = name
        self.courses = []
        self.professors = []
        self.students = []

    def add_course(self, course):
        self.courses.append(course)
        print(f'Course {course.name} has been added successfully.')

    def add_student(self, student):
        self.students.append(student)
        print(f'Student {student.name} has been added successfully.')

    def add_professor(self, professor):
        self.professors.append(professor)
        print(f'Professor {professor.name} has been added successfully.')

    def get_course(self, course_id):
        for course in self.courses:
            if course.course_id == course_id:
                return course
        return None

    def __str__(self):
        courses = ", ".join(course.name for course in self.courses)
        students = ", ".join(student.name for student in self.students)
        professors = ", ".join(professor.name for professor in self.professors)
        return (f"University[Name: {self.name}, Courses: [{courses}], "
                f"Students: [{students}], Professors: [{professors}]]")



def demo():

    uni = University("Richfield")


    course1 = Course("DSC500", "Data Science 500", 2)
    course2 = Course("MATH512", "Mathematics 512", 2)
    uni.add_course(course1)
    uni.add_course(course2)


    student1 = Student("Aphiwe", 22, "40231", "Data Science")
    student2 = Student("Bob", 21, "40232", "Mathematics")
    uni.add_student(student1)
    uni.add_student(student2)

    prof1 = Professor("Mr Royal", 30, "P3021", "Computer Science")
    uni.add_professor(prof1)

    prof1.assign_course(course1)

    student1.enroll_course(course1)
    student2.enroll_course(course1)

    student1.drop_course(course1)

    print(uni)
    print(course1)
    print(course2)
    print(student1)
    print(student2)
    print(prof1)

demo()
