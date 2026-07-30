from django.db import models
from django import forms

# Create your models here.

class Topic(models.Model):
    Topic_name = models.CharField(max_length=20, primary_key=True)

    def __str__(self):
        return str(self.Topic_name)
        
class Webpage(models.Model):
    Topic_name = models.ForeignKey(Topic, on_delete=models.CASCADE)
    Name = models.CharField(max_length=20)
    Url = models.URLField(unique=True)

    Email = models.EmailField()


    def __str__(self):
        return str(self.Name)


class Accessrecord(models.Model):
    Name = models.ForeignKey(Webpage,on_delete=models.CASCADE)
    Author = models.CharField()
    Date = models.DateField(auto_now_add=True)

    def __str__(self):
        return str(self.Author)


