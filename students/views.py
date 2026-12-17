from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def student_list(request):
    students = Student.objects.all().order_by('roll_number')
    total_count = Student.objects.count()
    query = request.GET.get('q', '').strip()
    if query:
        students = students.filter(
            Q(student_name__icontains=query) | Q(roll_number__icontains=query)
        )
    return render(
        request,
        'student_list.html',
        {
            'students': students,
            'total_count': total_count,
            'query': query,
        },
    )


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('student_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm()
    return render(
        request,
        'add_student.html',
        {'form': form, 'title': 'Add Student'},
    )


def edit_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm(instance=student)
    return render(
        request,
        'edit_student.html',
        {'form': form, 'title': 'Edit Student', 'student': student},
    )


def delete_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student},
    )
