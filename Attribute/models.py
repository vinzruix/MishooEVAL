from django.db import models

from Academic.models import Subject


# Create your models here.

class Attribute(models.Model):

    kind_choices = [
        ('transversal', 'Transversal'),
        ('specific', 'Specific'),
    ]

    name = models.CharField(max_length=50)
    kind = models.CharField(max_length=20,choices=kind_choices)
    subject = models.ForeignKey(Subject, related_name='attributes', on_delete=models.CASCADE)
    value = models.DecimalField(decimal_places=0,max_digits=3)

class Reach(models.Model):
    attribute = models.ForeignKey(Attribute, related_name="reaches", on_delete=models.CASCADE)
    description = models.CharField(max_length=256)
    value = models.DecimalField(decimal_places=0,max_digits=3)
    values_description =models.JSONField()


