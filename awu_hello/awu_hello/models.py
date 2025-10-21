from django.db import models

# Create your models here.

class Message(models.Model):
    text = models.CharField(max_length=500)
    date_added = models.DateTimeField(auto_now_add=True)
    name = models.CharField(max_length=20)
    def __str__(self):
        return self.text + "\nuser:\n" + self.name

class Word(models.Model):
    date_added = models.DateTimeField(auto_now_add=True)
    title = models.CharField(max_length=50)
    word = models.CharField(max_length=500)
    author = models.CharField(max_length=20)
    def __str__(self):
        return self.word + "\nauthor:\n" + self.author