from django.db import models

class Basic_Info(models.Model):
    name = models.CharField(max_length=100)
    occupation = models.CharField(max_length=100)
    age = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} - {self.occupation} ({self.age})"
