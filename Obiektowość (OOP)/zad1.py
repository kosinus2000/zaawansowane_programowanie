class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        if not self.marks:
            return False
        if sum(self.marks)/len(self.marks) > 50:
            return True
        else:
            return False

    def __str__(self):
        return f"""
        Name: {self.name}
        Marks: {self.marks}
        """


ania = Student("Ania", [60, 45, 70])
bartek = Student("Bartek", [30, 40, 20])
hania = Student("Hania", [0])
print(ania.is_passed())
print(bartek.is_passed())
print(hania.is_passed())
