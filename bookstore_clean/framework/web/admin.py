from django.contrib import admin
from .models import BookModel

# Đăng ký model để quản lý trên trang Admin
admin.site.register(BookModel)