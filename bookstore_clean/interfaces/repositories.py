from abc import ABC, abstractmethod
from domain.entities import Book

class BookRepository(ABC):
    @abstractmethod
    def get_all_books(self) -> list[Book]:
        pass

    @abstractmethod
    def add_book(self, book: Book):
        pass