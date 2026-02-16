from django.db import models

# Create your models here.

class Course(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
    

    def __repr__(self):
        return f"pk: {self.pk} name {self.name}"

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    birth_year = models.IntegerField()
    phone_number = models.CharField(max_length=13)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    
    def __str__(self):
        return self.full_name
    

    def __repr__(self):
        return f"pk: {self.pk} name {self.full_name}"

