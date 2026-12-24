class student_class:
    def __init__(self, Name , Lastname, Number, grades):
        self.Name = Name
        self.Lastname = Lastname
        self.Number = Number
        self.grades = grades

    def average(self):
        self.average = sum(self.grades) / len(self.grades)
        return (self.average)


student = student_class("lisa", "Emily", "1023653", [15, 20, 18, 20, 17, 16])

student.average()