from django.db import models

# Create your models here.
class user_table(models.Model):
    Name = models.CharField(max_length=200)
    Place = models.CharField(max_length=200)
    Gender = models.CharField(max_length=200)
    State = models.CharField(max_length=200)
    Email = models.CharField(max_length=200)
    Phone = models.BigIntegerField()