from django.contrib import admin
from django.urls import path
from core.views import add_to_cart

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cart/add/<int:book_id>/', add_to_cart),
]
