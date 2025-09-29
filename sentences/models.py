from django.db import models
from django.conf import settings
from django.core.files import File
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Sentence(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="sentences")
    english = models.TextField()
    hebrew = models.TextField()
    phonetic = models.TextField(blank=True, null=True)
    audio = models.FileField(upload_to="audio/", blank=True, null=True)

    def __str__(self):
        return f"{self.category.name} - {self.english[:40]}"