from django.db import models
from django.utils.text import slugify




class GenderChoice(models.TextChoices):
    MALE = 'male', "Male"
    FEMALE = 'female', "Female"
    

class ProfessionChoice(models.TextChoices):
    BACKEND = 'backend', "Backend"
    FRONTEND = 'frontend', "Frontend"
    ENGLISH = 'english', "English"
    RUSSIAN = 'russian', "Russian"
    MATH = 'math', "Math"
    


class Univer(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            slug = slugify(self.name)
            counter = 1
            while Univer.objects.filter(slug=slug).exists():
                slug = f"{slugify(self.name)}-{counter}"
                counter += 1
            self.slug = slug
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name
class Teacher(models.Model):
    fullname = models.CharField(max_length=100)
    phone = models.CharField(max_length=50)
    gender = models.CharField(max_length=50, choices=GenderChoice.choices, default=GenderChoice.MALE)
    univer = models.ForeignKey(Univer, on_delete=models.CASCADE, related_name="teacher")
    profession = models.CharField(max_length = 100,choices=ProfessionChoice.choices, default=ProfessionChoice.BACKEND)
    

    def __str__(self):
        return self.fullname

class Student(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=50)
    gender = models.CharField(max_length=50, choices=GenderChoice.choices, default=GenderChoice.MALE)
    univer = models.ForeignKey(Univer, on_delete=models.CASCADE, related_name="student")
    course = models.PositiveSmallIntegerField(default=1)
    is_active = models.BooleanField(default=True)
    
    
    def __str__(self):
        return self.name