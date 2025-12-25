from django.contrib import admin
from .models import UserModel,student_enquiry_model
# Register your models here.

# @admin.register(UserModel)
# class UserModelAdmin(admin.ModelAdmin):
#     list_display = ["id", "name", "father_name","dob","gender","email","number","country","state","city","pincode","address","password","role","status","total_experience","notice_period","company_name","last_salary","salary_slip","aadhar","status","pan","is_active"]
admin.site.register(UserModel)
    
# @admin.register(student_enquiry_model)
# class student_enquiry_Admin (admin.ModelAdmin):
#     list_display = ["id","name","father_name","dob","gender","email","number","country","state","city","pincode","address","education","school","university","collage","status","course","enquiry_taken_by","remark","director_meeting","is_read"]

admin.site.register(student_enquiry_model)