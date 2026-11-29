from Book import Book


class Order:
    def __init__(self, employee, student, books: list[Book], order_date):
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
