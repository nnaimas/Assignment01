from django.http import JsonResponse
from .models import Book


def get_book_api(request, book_id):
    try:
        # Tìm sách theo ID
        book = Book.objects.get(pk=book_id)

        # Trả về dữ liệu dạng JSON
        return JsonResponse({
            'id': book.id,
            'title': book.title,
            'price': book.price,
            'stock': book.stock
        })
    except Book.DoesNotExist:
        return JsonResponse({'error': 'Book not found'}, status=404)
