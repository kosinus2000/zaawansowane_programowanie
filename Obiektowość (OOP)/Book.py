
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
