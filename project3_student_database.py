class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    def average_marks(self):
        total = 0
        count = 0
        if self.marks:
            for mark in self.marks:
                total += mark
                count += 1
            return total / count
        else:
            return 0
    
    def get_grade(self):
        avg = self.average_marks()
        if avg >= 85:
            return 'A'
        elif avg >= 70:
            return 'B'
        elif avg >= 50:
            return 'C'
        else:
            return 'Fail'

class StudentDataBase:
    def __init__(self, students):
        self.students = students

    def add_student(self, student):
        self.students.append(student)
    
    def show_all_students(self):
        if self.students:
            for student in self.students:
                print(f"{student.name} | Avg: {student.average_marks()} | Grade: {student.get_grade()}")
        else:
            print("Nothing to visible")

    def class_average(self):
        if self.students:
            total = 0
            count = 0
            for student in self.students:
                student_avg = student.average_marks()
                total += student_avg
                count += 1
            
            return total / count
        else:
            print("Nothing to visible")
    
    def top_student(self):
        top = None
        max_avg = 0
        for student in self.students:
            student_avg = student.average_marks()
            if max_avg < student_avg:
                max_avg = student_avg
                top = student
        
        return top
    
    def failed_students(self):
        failed = []
        for student in self.students:
            student_grade = student.get_grade()
            if student_grade == 'Fail':
                failed.append(student)
        
        return failed


        

s1 = Student("Faizan", [80, 50, 98, 75, 60, 88])
s2 = Student("Taha", [91, 23, 55, 87, 99, 100])
s3 = Student("Ali", [70, 65, 60])
s4 = Student("Ahmed", [30, 40, 20])

db = StudentDataBase([s1, s2, s3, s4])
db.show_all_students()
print(db.class_average())
print(db.top_student().name)
failed = db.failed_students()
for f in failed:
    print(f.name)