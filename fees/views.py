from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Fee
from students.models import Student
from django.db.models import Sum

@login_required
def fee_register(request):

    students = Student.objects.all()

    if request.method == 'POST':

        student_id = request.POST.get('student')
        total_fees = request.POST.get('total_fees')
        paid_amount = request.POST.get('paid_amount')
        payment_date = request.POST.get('payment_date')
        payment_mode = request.POST.get('payment_mode')
        description = request.POST.get('description')

        Fee.objects.create(
            student_id=student_id,
            total_fees=total_fees,
            paid_amount=paid_amount,
            payment_date=payment_date,
            payment_mode=payment_mode,
            description=description
        )

        return redirect('fee_register')

    return render(request, 'fees/fee_form.html', {
        'students': students
    })

@login_required
def fee_list(request):

    fees = Fee.objects.all().order_by('-id')

    total_fees = fees.aggregate(Sum('total_fees'))['total_fees__sum'] or 0

    paid_fees = fees.aggregate(Sum('paid_amount'))['paid_amount__sum'] or 0

    remaining_fees = total_fees - paid_fees

    for fee in fees:
        fee.remaining_fees = fee.total_fees - fee.paid_amount

    return render(request, 'fees/fee_list.html', {
        'fees': fees,
        'total_fees': total_fees,
        'paid_fees': paid_fees,
        'remaining_fees': remaining_fees,
    })

@login_required
def edit_fee(request, id):

    fee = get_object_or_404(Fee, id=id)

    if request.method == 'POST':

        fee.total_fees = request.POST.get('total_fees')
        fee.paid_amount = request.POST.get('paid_amount')
        fee.payment_date = request.POST.get('payment_date')
        fee.payment_mode = request.POST.get('payment_mode')
        fee.description = request.POST.get('description')

        fee.save()

        return redirect('fee_list')

    return render(request, 'fees/fee_edit.html', {'fee': fee})

@login_required
def delete_fee(request, id):

    fee = get_object_or_404(Fee, id=id)

    if request.method == 'POST':
        fee.delete()
        return redirect('fee_list')

    return render(request, 'fees/fee_delete.html', {'fee': fee})