from django.db import models

# Create your models here.

class user_login (models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

class user_role (models.Model):
    role = models.CharField()

    def __str__(self):
        return self.role
    
class Courses (models.Model):
    course = models.CharField()

    def __str__(self):
        return self.course