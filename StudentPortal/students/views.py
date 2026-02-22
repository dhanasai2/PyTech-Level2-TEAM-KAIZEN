from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.http import HttpResponse
import csv
from .models import Student
from .forms import StudentForm, RegistrationForm


# ── Authentication Views ────────────────────────────────────────────────

def register_view(request):
    """Handle user registration."""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Account created successfully! Welcome, {user.username}.')
            return redirect('dashboard')
    else:
        form = RegistrationForm()

    return render(request, 'students/register.html', {'form': form})


# ── Dashboard View ──────────────────────────────────────────────────────

@login_required
def dashboard(request):
    """Display dashboard with statistics and overview."""
    total = Student.objects.count()
    male_count = Student.objects.filter(gender='M').count()
    female_count = Student.objects.filter(gender='F').count()

    # Department breakdown
    departments = (
        Student.objects.values('department')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

    # Year breakdown
    years = (
        Student.objects.values('year_of_study')
        .annotate(count=Count('id'))
        .order_by('year_of_study')
    )

    # Recent students (last 5)
    recent_students = Student.objects.order_by('-created_at')[:5]

    context = {
        'total': total,
        'male_count': male_count,
        'female_count': female_count,
        'departments': departments,
        'years': years,
        'recent_students': recent_students,
        'dept_labels': [d['department'] for d in departments],
        'dept_counts': [d['count'] for d in departments],
        'year_labels': [f"Year {y['year_of_study']}" for y in years],
        'year_counts': [y['count'] for y in years],
    }
    return render(request, 'students/dashboard.html', context)


# ── Student CRUD Views ──────────────────────────────────────────────────

@login_required
def student_list(request):
    """Display all student records with advanced filtering."""
    students = Student.objects.all()

    # Text search
    query = request.GET.get('q', '').strip()
    if query:
        students = students.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(roll_number__icontains=query) |
            Q(email__icontains=query) |
            Q(department__icontains=query)
        )

    # Filter by gender
    gender = request.GET.get('gender', '').strip()
    if gender in ('M', 'F'):
        students = students.filter(gender=gender)

    # Filter by department
    department = request.GET.get('department', '').strip()
    if department:
        students = students.filter(department=department)

    # Filter by year
    year = request.GET.get('year', '').strip()
    if year:
        try:
            students = students.filter(year_of_study=int(year))
        except ValueError:
            pass

    # Sorting
    sort = request.GET.get('sort', 'roll_number')
    direction = request.GET.get('dir', 'asc')
    valid_sorts = ['roll_number', 'first_name', 'last_name', 'department',
                   'year_of_study', 'email', 'created_at']
    if sort in valid_sorts:
        order_field = f'-{sort}' if direction == 'desc' else sort
        students = students.order_by(order_field)

    # View mode (table or card)
    view_mode = request.GET.get('view', 'table')

    # Gather unique departments and years for filter dropdowns
    all_departments = (
        Student.objects.values_list('department', flat=True)
        .distinct()
        .order_by('department')
    )
    all_years = (
        Student.objects.values_list('year_of_study', flat=True)
        .distinct()
        .order_by('year_of_study')
    )

    context = {
        'students': students,
        'query': query,
        'gender': gender,
        'department': department,
        'year': year,
        'sort': sort,
        'dir': direction,
        'view_mode': view_mode,
        'all_departments': all_departments,
        'all_years': all_years,
        'total_count': Student.objects.count(),
        'filtered_count': students.count(),
    }
    return render(request, 'students/student_list.html', context)


@login_required
def student_detail(request, pk):
    """Display a single student's details."""
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})


@login_required
def student_create(request):
    """Add a new student record."""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Student "{student.full_name()}" added successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Add Student',
    })


@login_required
def student_update(request, pk):
    """Update an existing student record."""
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f'Student "{student.full_name()}" updated successfully!')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Update Student',
        'student': student,
    })


@login_required
def student_delete(request, pk):
    """Delete a student record."""
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        name = student.full_name()
        student.delete()
        messages.success(request, f'Student "{name}" deleted successfully!')
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student,
    })


# ── Export View ─────────────────────────────────────────────────────────

@login_required
def export_students_csv(request):
    """Export all student records as a CSV file."""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students_export.csv"'

    writer = csv.writer(response)
    writer.writerow([
        'Roll Number', 'First Name', 'Last Name', 'Email',
        'Gender', 'Date of Birth', 'Phone', 'Department',
        'Year of Study', 'Address',
    ])

    for s in Student.objects.all():
        writer.writerow([
            s.roll_number, s.first_name, s.last_name, s.email,
            s.get_gender_display(), s.date_of_birth, s.phone,
            s.department, s.year_of_study, s.address,
        ])

    return response
