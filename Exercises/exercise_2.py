class Student:
    def __init__(self, name: str, student_id: int):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade: int) -> None:
        self.grades.append(grade)

    def get_average(self) -> int | float:
        if len(self.grades) != 0:
            return sum(self.grades) / len(self.grades)
        return 0    

    def display_info(self) -> None:
        print(f"Name: {self.name}\nStudent ID: {self.student_id}\nAverage Grade: {self.get_average()}")

my_student = Student("Ben", 15)
my_student.add_grade(90)
my_student.add_grade(50)
my_student.display_info()