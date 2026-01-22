from domain.entities import Book
from interfaces.repositories import BookRepository
from web.models import BookModel

class DjangoBookRepository(BookRepository):
    def get_all_books(self) -> list[Book]:
        # Lấy dữ liệu từ Django ORM
        orm_books = BookModel.objects.all()
        # Chuyển đổi sang Domain Entity
        return [
            Book(
                id=b.id,
                title=b.title,
                author=b.author,
                price=float(b.price),
                stock=b.stock
            )
            for b in orm_books
        ]

    def add_book(self, book: Book):
        BookModel.objects.create(
            title=book.title,
            author=book.author,
            price=book.price,
            stock=book.stock
        )