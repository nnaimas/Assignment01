from domain.entities import Book
from interfaces.repositories import BookRepository

class ListBooksUseCase:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    def execute(self):
        return self.repository.get_all_books()

class CreateBookUseCase:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    def execute(self, title, author, price, stock):
        book = Book(id=None, title=title, author=author, price=price, stock=stock)
        self.repository.add_book(book)