from django.db import models

from Attribute.models import Reach
from Auth.models import User


# Create your models here.


class Evaluation(models.Model):
    reach = models.ForeignKey(Reach, related_name='evaluation', on_delete=models.CASCADE),
    score = models.DecimalField(max_digits=3, decimal_places=0)
    evaluator = models.ForeignKey(User,related_name='evaluation',on_delete=models.DO_NOTHING)
