from django.db import models
from django.conf import settings
from courses.models import Course

class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=255)
    father_name = models.CharField(max_length=255)
    age = models.IntegerField()
    address = models.TextField()
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.full_name


class CourseApplication(models.Model):
    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    )

    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    applied_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.full_name} → {self.course.name}"
