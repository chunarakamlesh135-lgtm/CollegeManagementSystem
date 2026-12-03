from django.db import models
# Create your models here.
class Student(models.Model):
    GENDER_CHOICES=[
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    full_name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=20)
    gender=models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth=models.DateField()
    address=models.TextField()
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name