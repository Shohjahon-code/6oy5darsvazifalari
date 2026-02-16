from django.urls import path
from .views import index, course_student, student_detail

urlpatterns = [
    path('', index, name='home'),
    path('course/<int:course_id>/',course_student, name='by_course'),
    path('student/<int:pk>/', student_detail, name='detail'),
]
