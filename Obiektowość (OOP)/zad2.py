from zad1 import Student


class Library:
    def __init__(self, city, street, zip_code, open_hours: str, phone):
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.open_hours = open_hours
        self.phone = phone

    def __str__(self):
        return f"""
        Miasto: {self.city}
        Ulica: {self.street}
        Kod pocztowy: {self.zip_code}
        Godziny otwarcia: {self.open_hours}
        Telefon: {self.phone}
        """


class Employee:
    def __init__(self, first_name, last_name, hire_date, birth_date,
                 city, street, zip_code, phone):
        self.first_name = first_name
        self.last_name = last_name
        self.hire_date = hire_date
        self.birth_date = birth_date
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.phone = phone

    def __str__(self):
        return f"""
        Imie: {self.first_name}
        Nazwisko: {self.last_name}
        Data zatrudnienia: {self.hire_date}
        Data urodzenia: {self.birth_date}
        Miasto: {self.city}
        Ulica: {self.street}
        Kod pocztowy: {self.zip_code}
        Telefon: {self.phone}
        """


class Book:
    def __init__(self, library, publication_date, author_name,
                 author_surname, number_of_pages):
        self.library = library
        self.publication_date = publication_date
        self.author_name = author_name
        self.author_surname = author_surname
        self.number_of_pages = number_of_pages

    def __str__(self):
        return f"""
        Biblioteka: {self.library}
        Data publikacji {self.publication_date}
        Autor: {self.author_name} {self.author_surname}
        Numer stron: {self.number_of_pages}
        """


class Order:
    def __init__(self, employee, student, books: [Book], order_date):
        self.employee = employee
        self.student = student
        self.books = books
        self.order_date = order_date

    def __str__(self):
        books_str = ""
        for ele in self.books:
            books_str += str(ele) + "\n"
        return f"""
        Pracownik: {self.employee}
        Student: {self.student}
        Ksiazka: {books_str}
        Data wypozyczenia: {self.order_date}
        ----------------------------------------------------------------------
        """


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
