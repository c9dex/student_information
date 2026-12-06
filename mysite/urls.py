from django.contrib import admin
from django.urls import path
from students.views import student_form

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', student_form, name='student_form'),
]