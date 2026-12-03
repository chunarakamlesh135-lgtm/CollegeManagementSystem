from django.db import models
from students.models import Student

class Fee(models.Model):

    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    total_fees = models.DecimalField(max_digits=10, decimal_places=2)

    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    payment_date = models.DateField()

    payment_mode = models.CharField(max_length=50)

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.student.full_name
