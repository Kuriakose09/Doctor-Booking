from django.db import models
from django.core.validators import MinLengthValidator

# Create your models here.
class departments(models.Model):
    dep_name = models.CharField(max_length=50)
    dep_description = models.TextField()

    def __str__(self):
        return self.dep_name

class doctor(models.Model):
    doc_name = models.CharField(max_length=60)
    doc_spec = models.CharField(max_length=60)
    dep_name = models.ForeignKey(departments,on_delete=models.CASCADE)
    doc_img = models.ImageField(upload_to='doctors/')


    def __str__(self):
        return self.doc_name
    

class booking(models.Model):
    name = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    phone = models.CharField(max_length=10,
        validators=[MinLengthValidator(10)])
    email = models.EmailField()
    doc_name = models.ForeignKey(doctor,on_delete=models.CASCADE)
    booking_date = models.DateTimeField()

    def __str__(self):
        return self.name