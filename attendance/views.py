from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from students.models import Student
from .models import Attendance
from django.utils import timezone

@login_required
def mark_attendance(request):

    students = Student.objects.all()

    if request.method == 'POST':
        student_id = request.POST.get('student')
        date = request.POST.get('date')
        status = request.POST.get('status')
        remarks = request.POST.get('remarks')

        student = Student.objects.get(id=student_id)

        Attendance.objects.create(
            student=student,
            date=date,
            status=status,
            remarks=remarks
        )

        messages.success(request, 'Attendance marked successfully!')

        return redirect('attendance_list')

    return render(request, 'attendance/mark_attendance.html', {
        'students': students
    })

@login_required
def attendance_list(request):

    search = request.GET.get('search')
    status = request.GET.get('status')
    date = request.GET.get('date')

    attendances = Attendance.objects.select_related('student').order_by('-date')

    if search:
        attendances = attendances.filter(
            student__full_name__icontains=search
        )

    if status:
        attendances = attendances.filter(status=status)

    if date:
        attendances = attendances.filter(date=date)

    return render(request, 'attendance/attendance_list.html', {
        'attendances': attendances,
        'search': search,
        'status': status
    })


@login_required
def edit_attendance(request, id):

    attendance = Attendance.objects.get(id=id)

    students = Student.objects.all()

    if request.method == 'POST':

        student_id = request.POST.get('student')
        attendance.date = request.POST.get('date')
        attendance.status = request.POST.get('status')
        attendance.remarks = request.POST.get('remarks')

        attendance.student = Student.objects.get(id=student_id)

        attendance.save()

        messages.success(request, 'Attendance updated successfully!')

        return redirect('attendance_list')

    return render(request, 'attendance/edit_attendance.html', {
        'attendance': attendance,
        'students': students
    })

@login_required
def delete_attendance(request, id):

    attendance = Attendance.objects.get(id=id)

    if request.method == 'POST':

        attendance.delete()

        messages.success(request, 'Attendance deleted successfully!')

        return redirect('attendance_list')

    return render(request, 'attendance/delete_attendance.html', {
        'attendance': attendance
    })


def attendance_dashboard(request):

    total_attendance = Attendance.objects.count()

    present_count = Attendance.objects.filter(
        status='Present'
    ).count()

    absent_count = Attendance.objects.filter(
        status='Absent'
    ).count()

    today_attendance = Attendance.objects.filter(
        date=timezone.localdate()
    ).count()

    return render(request, 'attendance/attendance_dashboard.html', {
        'total_attendance': total_attendance,
        'present_count': present_count,
        'absent_count': absent_count,
        'today_attendance': today_attendance,
    })
