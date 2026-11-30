class Student:
    college = "PESCE"

    @classmethod
    def change_college(cls, new_college):
       cls.college = new_college
       return new_college


s1 = Student()

print(s1.change_college("MIT"))

print(Student.college)