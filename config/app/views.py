from django.shortcuts import render

# Create your views here.
from django.http import HttpRequest
from .models import Course, Student

def index(request: HttpRequest):
    courses = Course.objects.all()
    students = Student.objects.all()

    context = {
        "title": "vazifa",
        "courses": courses,
        "students": students,
    }

    return render(request, "app/index.html", context)


def course_student(request, course_id):
    coursesies = Course.objects.get(pk=course_id)
    students = Student.objects.filter (course_id=course_id)
    courses = Course.objects.all()
   
    context = {
        "course_names": coursesies.name,
        "students": students,
        "courses": courses,
    }

    return render(request, "app/index.html", context)
    

def student_detail(request, pk):
    student = Student.objects.get(pk=pk)

    context = {
        "student": student
    }
    return render(request, "app/detail.html", context)