class Person:
    def walk(self):
        print("Walk")

    def talk(self):
        print("Talk")

class Teacher(Person):
    def teach(self):
        print("Teach")

class Student(Person):
    def study(self):
        print("Study")

T=Teacher()
T.walk()
T.talk()
T.teach()
print()
S=Student()
S.walk()
S.talk()
S.study()