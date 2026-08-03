from django.db import models

class Concrete(models.Model):
    name = models.CharField(max_length=30)
    job_position =models.CharField(max_length=30)
    Exprience = models.IntegerField()
    address = models.CharField(max_length=25)

    def __str__(self):

        self.name