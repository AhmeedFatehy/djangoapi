from django.core.exceptions import ValidationError
from django.db import models

LEVEL_CHOICES = [(f'L{i}', f'L{i}') for i in range(1, 7)]
GENDER_CHOICES = [('M', 'Male'), ('F', 'Female'), ('O', 'Other')]

class Teacher(models.Model):
    name = models.CharField(max_length=120)
    age = models.PositiveIntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=140)
    hours = models.PositiveIntegerField()
    level = models.CharField(max_length=2, choices=LEVEL_CHOICES)
    teacher = models.ForeignKey(Teacher, null=True, blank=True, on_delete=models.SET_NULL, related_name='courses')

    def __str__(self):
        return self.name

class Student(models.Model):
    phone = models.CharField(max_length=20, unique=True)
    image = models.ImageField(upload_to='students/', null=True, blank=True)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    address = models.TextField()
    level = models.CharField(max_length=2, choices=LEVEL_CHOICES)
    courses = models.ManyToManyField(Course, through='Enrollment', related_name='students')

    def __str__(self):
        return self.phone

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    grade = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        unique_together = ('student', 'course')

    def clean(self):
        if self.student.level != self.course.level:
            raise ValidationError('Student level must match course level.')
        if self.course.teacher is None:
            raise ValidationError('Course must have a teacher before enrollment.')

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)