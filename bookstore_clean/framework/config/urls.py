from django.contrib import admin
from django.urls import path, include  # <--- 1. Nhớ thêm 'include' vào đây

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 2. Thêm dòng này để Django biết tìm các URL của app 'web'
    path('', include('web.urls')), 
]