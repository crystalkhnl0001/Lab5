class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show_details(self):
        print(f"Name: {self.name}, Marks: {self.marks}")
student1 = Student("Alice", 85)
student2 = Student("Bob", 92)
student3 = Student("Charlie", 78)
student1.show_details()
student2.show_details()
student3.show_details()
