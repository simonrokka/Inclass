class Student:
    def __init__(self, name, gender, answer="present_teacher"):
        self.name = name
        self.answer = answer
        self.gender = gender

class Teacher:
    def __init__(self, name):
        self.name = name
        self.students = []
        print(self.name + " teaches Software 2")

    def add_student(self, student ):
        self.students.append(student)
        print(student.name + " is present")

        print(student.gender)

    def remove_student(self, student):
        self.students.remove(student)
        print(student.name+ " is absent")
        return
student1 = Student("John", "male")
student2 = Student("Cena", "female")
student3 = Student("Orton", "male")

teacher = Teacher("Kirpal Singh")
teacher.add_student(student1)
teacher.add_student(student2)
teacher.add_student(student3)

teacher.remove_student(student1)







