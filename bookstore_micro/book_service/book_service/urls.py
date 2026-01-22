from django.contrib import admin
from django.urls import path
from core.views import get_book_api  # Import hàm vừa viết

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/books/<int:book_id>/', get_book_api),
]
