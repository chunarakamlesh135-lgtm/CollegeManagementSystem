from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from .models import Faculty
from django.db.models import Count
from django.contrib.auth.decorators import login_required
@login_required
def add_faculty(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')
        designation = request.POST.get('designation')
        qualification = request.POST.get('qualification')
        joining_date = request.POST.get('joining_date')

        Faculty.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            department=department,
            designation=designation,
            qualification=qualification,
            joining_date=joining_date
        )

        return redirect('add_faculty')

    return render(request, 'faculty/add_faculty.html')


@login_required
def faculty_list(request):
    query = request.GET.get('search')
    department = request.GET.get('department')
    sort_by = request.GET.get('sort', 'full_name')
    faculties = Faculty.objects.all()

    if query:
        faculties = faculties.filter(
            full_name__icontains=query
        )

    if department:
        faculties = faculties.filter(
            department__iexact=department
        )
        if sort_by == 'full_name':
            faculties = faculties.order_by('full_name')

        elif sort_by == 'department':
            faculties = faculties.order_by('department')

        elif sort_by == 'joining_date':
            faculties = faculties.order_by('-joining_date')
    # Department-wise Faculty Count
    department_summary = Faculty.objects.values(
        'department'
    ).annotate(
        total=Count('id')
    ).order_by('department')

    # Pagination
    paginator = Paginator(faculties, 5)
    page_number = request.GET.get('page')
    faculties = paginator.get_page(page_number)

    departments = Faculty.objects.values_list(
        'department', flat=True
    ).distinct()

    return render(request, 'faculty/faculty_list.html', {
        'faculties': faculties,
        'departments': departments,
        'selected_department': department,
        'search_query': query,
        'department_summary': department_summary,
        'sort_by': sort_by

    })


@login_required
def edit_faculty(request, id):
    faculty = get_object_or_404(Faculty, id=id)

    if request.method == 'POST':
        faculty.full_name = request.POST.get('full_name')
        faculty.email = request.POST.get('email')
        faculty.phone = request.POST.get('phone')
        faculty.department = request.POST.get('department')
        faculty.designation = request.POST.get('designation')
        faculty.qualification = request.POST.get('qualification')
        faculty.joining_date = request.POST.get('joining_date')

        faculty.save()

        return redirect('faculty_list')

    return render(request, 'faculty/edit_faculty.html', {
        'faculty': faculty
    })

@login_required
def delete_faculty(request, id):
    faculty = get_object_or_404(Faculty, id=id)

    if request.method == 'POST':
        faculty.delete()
        return redirect('faculty_list')

    return render(request, 'faculty/delete_faculty.html', {
        'faculty': faculty
    })

@login_required
def faculty_dashboard(request):
    total_faculty = Faculty.objects.count()
    total_departments = Faculty.objects.values('department').distinct().count()

    department_data = Faculty.objects.values('department').annotate(
        total=Count('id')
    )

    recent_faculty = Faculty.objects.order_by('-created_at')[:5]

    context = {
        'total_faculty': total_faculty,
        'total_departments': total_departments,
        'department_data': department_data,
        'recent_faculty': recent_faculty,
    }

    return render(request, 'faculty/faculty_dashboard.html', context)

@login_required
def faculty_dashboard(request):

    total_faculty = Faculty.objects.count()

    total_departments = Faculty.objects.values(
        'department'
    ).distinct().count()

    department_data = Faculty.objects.values(
        'department'
    ).annotate(
        total=Count('id')
    )

    recent_faculty = Faculty.objects.order_by(
        '-created_at'
    )[:5]

    context = {
        'total_faculty': total_faculty,
        'total_departments': total_departments,
        'department_data': department_data,
        'recent_faculty': recent_faculty,
    }

    return render(
        request,
        'faculty/faculty_dashboard.html',
        context
    )

@login_required
def faculty_detail(request, id):
    faculty = get_object_or_404(Faculty, id=id)

    return render(
        request,
        'faculty/faculty_detail.html',
        {'faculty': faculty}
    )