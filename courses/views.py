from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import render
from .models import Course
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

@login_required
def course_register(request):

    if request.method == 'POST':

        course_name = request.POST.get('course_name')
        course_code = request.POST.get('course_code')
        duration = request.POST.get('duration')
        fees = request.POST.get('fees')
        description = request.POST.get('description')

        Course.objects.create(
            course_name=course_name,
            course_code=course_code,
            duration=duration,
            fees=fees,
            description=description
        )

        return redirect('course_register')

    return render(request, 'courses/course_form.html')

@login_required
def course_list(request):

    courses = Course.objects.all().order_by('-id')

    return render(
        request,
        'courses/course_list.html',
        {'courses': courses}
    )

@login_required
def edit_course(request, id):

    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':

        course.course_name = request.POST.get('course_name')
        course.course_code = request.POST.get('course_code')
        course.duration = request.POST.get('duration')
        course.fees = request.POST.get('fees')
        course.description = request.POST.get('description')

        course.save()

        return redirect('course_list')

    return render(request, 'courses/course_edit.html', {'course': course})

@login_required
def delete_course(request, id):

    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        course.delete()
        return redirect('course_list')

    return render(request, 'courses/course_delete.html', {'course': course})
