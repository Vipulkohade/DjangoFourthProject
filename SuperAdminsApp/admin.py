from django.contrib import admin
from .models import user_login,user_role,Courses
# Register your models here.


@admin.register(user_login)
class user_login_Admin (admin.ModelAdmin):
    list_display = ['id','email','password']


@admin.register(user_role)
class user_role (admin.ModelAdmin):
    list_display = ['id','role']


@admin.register(Courses)
class course_Admin(admin.ModelAdmin):
    list_display = ['id','course']