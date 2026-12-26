# views.py
from django.shortcuts import render
from .models import Students, Teacher,Group

def home(request):
    students = Students.objects.count()
    teacher = Teacher.objects.count()
    group = Group.objects.count()

    
    return render(request, 'base.html',{'students': students,'teacher': teacher,'group':group })

def list_teachers(request):
    teacher = Teacher.objects.all()
    return render(request, 'teacher.html',{'teacher': teacher})


def list_students(request):
    students = Students.objects.all()
    return render(request, 'students.html',{'students': students})



def detail_stud(request, pk):
    student = Students.objects.get(pk=pk)
    return render(request, 'detail.html',{'student': student})
