from django.http import JsonResponse
from infrastructure.repositories import DjangoBookRepository
from usecases.book_usecases import ListBooksUseCase

def list_books_api(request):
    # 1. Khởi tạo Repository
    repo = DjangoBookRepository()
    
    # 2. Khởi tạo Use Case và tiêm Repository vào
    usecase = ListBooksUseCase(repo)
    
    # 3. Thực thi
    books = usecase.execute()
    
    # 4. Trả về kết quả
    data = [
        {"id": b.id, "title": b.title, "price": b.price} 
        for b in books
    ]
    return JsonResponse({"books": data})