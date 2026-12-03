from fees.models import Fee
from reportlab.pdfgen import canvas
from io import BytesIO
from django.http import HttpResponse
from openpyxl import Workbook
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Student
from django.core.paginator import Paginator
from faculty.models import Faculty
from courses.models import Course
from django.db.models import Sum

@login_required
def student_register(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        gender = request.POST.get('gender')
        date_of_birth = request.POST.get('date_of_birth')
        address = request.POST.get('address')
        photo = request.FILES.get('photo')

        Student.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            gender=gender,
            date_of_birth=date_of_birth,
            address=address,
            photo=photo
        )

        return redirect('student_register')

    return render(request, 'students/student_form.html')


@login_required
def student_list(request):
    students = Student.objects.all().order_by('-id')

    search = request.GET.get('search', '')
    gender = request.GET.get('gender', '')

    if search:
        students = students.filter(full_name__icontains=search)

    if gender:
        students = students.filter(gender=gender)

    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'students/student_list.html',
        {
            'students': page_obj,
            'page_obj': page_obj,
            'search': search,
            'gender': gender
        }
    )


@login_required
def edit_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':

        student.full_name = request.POST.get('full_name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.gender = request.POST.get('gender')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.address = request.POST.get('address')

        student.save()

        return redirect('student_list')

    return render(request, 'students/edit_student.html', {
        'student': student
    })

@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'students/delete_student.html', {'student': student})

@login_required
def student_list(request):
    query = request.GET.get('search')

    if query:
        students = Student.objects.filter(full_name__icontains=query)
    else:
        students = Student.objects.all()

    return render(request, 'students/student_list.html', {
        'students': students
    })

@login_required
def student_profile(request, id):
    student = get_object_or_404(Student, id=id)

    return render(
        request,
        'students/student_profile.html',
        {'student': student}
    )

@login_required
def export_students_excel(request):
    students = Student.objects.all().order_by('-id')

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Students"

    sheet.append([
        'ID',
        'Full Name',
        'Email',
        'Phone',
        'Gender',
        'Date of Birth',
        'Address'
    ])

    for student in students:
        sheet.append([
            student.id,
            student.full_name,
            student.email,
            student.phone,
            student.gender,
            str(student.date_of_birth),
            student.address
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = 'attachment; filename="students.xlsx"'

    workbook.save(response)

    return response

@login_required
def export_students_pdf(request):
    students = Student.objects.all().order_by('-id')

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)

    pdf.setTitle("Student Records")

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(180, 800, "College Student Records")

    y = 760

    pdf.setFont("Helvetica", 10)

    for student in students:
        if y < 80:
            pdf.showPage()
            y = 800
            pdf.setFont("Helvetica", 10)

        pdf.drawString(50, y, f"ID: {student.id}")
        y -= 18

        pdf.drawString(50, y, f"Name: {student.full_name}")
        y -= 18

        pdf.drawString(50, y, f"Email: {student.email}")
        y -= 18

        pdf.drawString(50, y, f"Phone: {student.phone}")
        y -= 18

        pdf.drawString(50, y, f"Gender: {student.gender}")
        y -= 18

        pdf.drawString(50, y, f"DOB: {student.date_of_birth}")
        y -= 18

        pdf.drawString(50, y, f"Address: {student.address[:80]}")
        y -= 30

    pdf.save()

    response = HttpResponse(
        buffer.getvalue(),
        content_type='application/pdf'
    )

    response['Content-Disposition'] = 'attachment; filename="students.pdf"'

    buffer.close()

    return response


@login_required
def student_dashboard(request):
    total_students = Student.objects.count()

    male_students = Student.objects.filter(
        gender='Male'
    ).count()

    female_students = Student.objects.filter(
        gender='Female'
    ).count()

    recent_students = Student.objects.order_by(
        '-created_at'
    )[:5]

    return render(
        request,
        'students/student_dashboard.html',
        {
            'total_students': total_students,
            'male_students': male_students,
            'female_students': female_students,
            'recent_students': recent_students,
        }
    )

@login_required
def admin_dashboard(request):

    if not request.user.is_superuser:
        return redirect('student_dashboard')

    total_students = Student.objects.count()
    total_faculty = Faculty.objects.count()
    total_courses = Course.objects.count()

    total_fees_collected = Fee.objects.aggregate(
        total=Sum('paid_amount')
    )['total'] or 0

    return render(request, 'students/admin_dashboard.html', {
        'total_students': total_students,
        'total_faculty': total_faculty,
        'total_courses': total_courses,
        'total_fees_collected': total_fees_collected,
    })

