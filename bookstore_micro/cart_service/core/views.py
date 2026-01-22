import requests
from django.http import JsonResponse


def add_to_cart(request, book_id):
    book_service_url = f"http://127.0.0.1:8002/api/books/{book_id}/"

    try:
        response = requests.get(book_service_url)

        if response.status_code == 200:
            book_data = response.json()

            return JsonResponse({
                'message': 'Success adding to cart',
                'from_book_service': {
                    'title': book_data['title'],
                    'price': book_data['price']
                }
            })
        else:
            return JsonResponse({'error': 'Book not found in Book Service'}, status=404)

    except requests.exceptions.ConnectionError:
        return JsonResponse({'error': 'Book Service is down!'}, status=503)
