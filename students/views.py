from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

# Home Page
def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})

# Add Student
def add_student(request):
    form = StudentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('/')

    return render(request, 'add_student.html', {'form': form})

# Update Student
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    form = StudentForm(request.POST or None, instance=student)

    if form.is_valid():
        form.save()
        return redirect('/')

    return render(request, 'update_student.html', {'form': form})

# Delete Student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('/')

    return render(request, 'delete_student.html', {'student': student})