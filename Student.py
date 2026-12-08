class Student:
    def __init__(self, name, id, age, gradeAvg):
        self.name = name
        self.id = id
        self.age = age
        self.gradeAvg = gradeAvg

    def show_info(self):
        print(f"Name: {self.name}, ID: {self.id}, Age: {self.age}, Average Grade: {self.gradeAvg}")
