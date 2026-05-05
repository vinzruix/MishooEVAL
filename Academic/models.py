from django.db import models

from Auth.models import User


# Create your models here.


class Subject(models.Model):
    name = models.CharField(max_length=50)
    key = models.CharField(max_length=10)
    teacher = models.ForeignKey(User, related_name='subjects', on_delete=models.DO_NOTHING)
    judge = models.ManyToManyField(User, related_name='judge_subjects')




