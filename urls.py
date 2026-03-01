from django.contrib import admin # Ye line check karo, honi chahiye
from django.urls import path
from editor.views import index, run_python_code # Apne naye function ko bhi yahan lao

urlpatterns = [
    path('admin/', admin.site.urls), # Yahan admin define ho jayega
    path('', index, name='index'),
    path('run-code/', run_python_code, name='run_code'),
]