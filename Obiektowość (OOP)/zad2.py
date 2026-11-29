from Student import Student
from Book import Book
from Library import Library
from Order import Order
from Employee import Employee


lib1 = Library("Katowice", "Kopernika 12", "40-001",
               "8:00-18:00", "32 111 22 33")
lib2 = Library("Gliwice", "Zwycięstwa 5", "44-100",
               "9:00-17:00", "32 444 55 66")

book1 = Book(lib1, "1997-06-26", "J.K.", "Rowling", 223)
book2 = Book(lib1, "1954-07-29", "J.R.R.", "Tolkien", 423)
book3 = Book(lib2, "1949-06-08", "George", "Orwell", 328)
book4 = Book(lib2, "1884-01-01", "Henryk", "Sienkiewicz", 520)
book5 = Book(lib1, "2008-08-01", "Andrzej", "Sapkowski", 332)

emp1 = Employee("Anna", "Kowalska", "2015-03-01", "1985-05-12",
                "Katowice", "Mickiewicza 3", "40-002", "600 100 200")
emp2 = Employee("Piotr", "Nowak", "2018-09-15", "1990-11-23",
                "Gliwice", "Dworcowa 8", "44-101", "600 300 400")
emp3 = Employee("Ewa", "Wiśniewska", "2020-01-10", "1995-02-02",
                "Katowice", "Chorzowska 20", "40-003", "600 500 600")

stud1 = Student("Ania", [60, 45, 70])
stud2 = Student("Bartek", [30, 40, 20])
stud3 = Student("Celina", [90, 85, 95])

order1 = Order(emp1, stud1, [book1, book2, book5], "2026-10-20")
order2 = Order(emp2, stud3, [book3, book4], "2026-10-24")

print(order1)
print(order2)
