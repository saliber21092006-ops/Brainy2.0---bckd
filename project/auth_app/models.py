from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Courses(models.Model):
    course = models.CharField(max_length=60)
    class Meta:
        verbose_name_plural = "Courses"
    def __str__(self):
        return self.course

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="user_profile")
    image = models.ImageField(upload_to='users/image', default='users/image/user.png')
    role = models.CharField(max_length=30, choices=[('libarian', 'Libarian'), ('user', 'User')])
    interested_course = models.ForeignKey(Courses, on_delete=models.CASCADE) # soon many-to-many field to select more interested course
    bio = models.TextField()

    def __str__(self):
        return f'{self.user.username.capitalize()}\'s Profile'