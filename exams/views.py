from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Exam, Marks
from students.models import Student

@login_required
def exam_register(request):

    if request.method == 'POST':

        exam_name = request.POST.get('exam_name')
        course = request.POST.get('course')
        exam_date = request.POST.get('exam_date')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')
        total_marks = request.POST.get('total_marks')
        description = request.POST.get('description')

        Exam.objects.create(
            exam_name=exam_name,
            course=course,
            exam_date=exam_date,
            start_time=start_time,
            end_time=end_time,
            total_marks=total_marks,
            description=description
        )

        return redirect('exam_list')

    return render(request, 'exams/exam_form.html')


@login_required
def exam_list(request):

    exams = Exam.objects.all().order_by('-id')

    return render(request, 'exams/exam_list.html', {
        'exams': exams
    })

@login_required
def edit_exam(request, id):

    exam = Exam.objects.get(id=id)

    if request.method == 'POST':

        exam.exam_name = request.POST.get('exam_name')
        exam.course = request.POST.get('course')
        exam.exam_date = request.POST.get('exam_date')
        exam.start_time = request.POST.get('start_time')
        exam.end_time = request.POST.get('end_time')
        exam.total_marks = request.POST.get('total_marks')
        exam.description = request.POST.get('description')

        exam.save()

        return redirect('exam_list')

    return render(request, 'exams/exam_edit.html', {
        'exam': exam
    })

@login_required
def delete_exam(request, id):

    exam = Exam.objects.get(id=id)

    if request.method == 'POST':
        exam.delete()
        return redirect('exam_list')

    return render(request, 'exams/exam_delete.html', {
        'exam': exam
    })

@login_required
def marks_entry(request):

    students = Student.objects.all()
    exams = Exam.objects.all()
    error = None

    if request.method == 'POST':

        student_id = request.POST.get('student')
        exam_id = request.POST.get('exam')
        obtained_marks = request.POST.get('obtained_marks')

        exam = get_object_or_404(Exam, id=exam_id)

        obtained_marks = int(obtained_marks)

        if obtained_marks < 0 or obtained_marks > exam.total_marks:

            error = f"Marks must be between 0 and {exam.total_marks}."

        else:

            Marks.objects.create(
                student_id=student_id,
                exam=exam,
                obtained_marks=obtained_marks
            )

            return redirect('marks_list')

    return render(request, 'exams/marks_form.html', {
        'students': students,
        'exams': exams,
        'error': error
    })

@login_required
def marks_list(request):

    marks = Marks.objects.select_related(
        'student', 'exam'
    ).all().order_by('-id')

    for record in marks:
        record.percentage = (
            record.obtained_marks / record.exam.total_marks
        ) * 100

        if record.percentage >= 35:
            record.result_status = 'Pass'
        else:
            record.result_status = 'Fail'

    return render(request, 'exams/marks_list.html', {
        'marks': marks
    })

@login_required
def edit_marks(request, id):

    record = get_object_or_404(Marks, id=id)

    students = Student.objects.all()
    exams = Exam.objects.all()
    error = None

    if request.method == 'POST':

        student_id = request.POST.get('student')
        exam_id = request.POST.get('exam')
        obtained_marks = int(request.POST.get('obtained_marks'))

        exam = get_object_or_404(Exam, id=exam_id)

        if obtained_marks < 0 or obtained_marks > exam.total_marks:

            error = f"Marks must be between 0 and {exam.total_marks}."

        else:

            record.student_id = student_id
            record.exam = exam
            record.obtained_marks = obtained_marks
            record.save()

            return redirect('marks_list')

    return render(request, 'exams/edit_marks.html', {
        'record': record,
        'students': students,
        'exams': exams,
        'error': error
    })

@login_required
def delete_marks(request, id):

    record = get_object_or_404(Marks, id=id)

    if request.method == 'POST':
        record.delete()
        return redirect('marks_list')

    return render(request, 'exams/delete_marks.html', {
        'record': record
    })

@login_required
def student_result_dashboard(request):

    students = Student.objects.all()
    selected_student = None
    marks = []
    total_obtained = 0
    total_maximum = 0
    overall_percentage = 0

    student_id = request.GET.get('student')

    if student_id:

        selected_student = get_object_or_404(
            Student, id=student_id
        )

        marks = Marks.objects.filter(
            student=selected_student
        ).select_related('exam')

        for record in marks:

            record.percentage = (
                record.obtained_marks / record.exam.total_marks
            ) * 100

            record.result_status = (
                'Pass' if record.percentage >= 35 else 'Fail'
            )

            total_obtained += record.obtained_marks
            total_maximum += record.exam.total_marks

        if total_maximum > 0:
            overall_percentage = (
                total_obtained / total_maximum
            ) * 100

    return render(request, 'exams/result_dashboard.html', {
        'students': students,
        'selected_student': selected_student,
        'marks': marks,
        'total_obtained': total_obtained,
        'total_maximum': total_maximum,
        'overall_percentage': overall_percentage
    })