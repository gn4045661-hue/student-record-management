from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    q = request.GET.get('q', '')
    students = Student.objects.all()
    if q:
        students = students.filter(name__icontains=q)
    
    total = students.count()
    avg = 0
    topper = None
    if total > 0:
        total_marks = sum(s.marks for s in students)
        avg = round(total_marks / total, 1)
        topper = students.order_by('-marks').first()
    
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            roll_number=request.POST.get('roll_number'),
            student_class=request.POST.get('student_class'),
            marks=request.POST.get('marks')
        )
        return redirect('/')
    return render(request, 'records/home.html', {'students': students, 'q': q, 'total': total, 'avg': avg, 'topper': topper})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('/')

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.roll_number = request.POST.get('roll_number')
        student.student_class = request.POST.get('student_class')
        student.marks = request.POST.get('marks')
        student.save()
        return redirect('/')
    return render(request, 'records/edit.html', {'s': student})