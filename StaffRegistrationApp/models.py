from django.db import models
from SuperAdminsApp.models import user_role,Courses

# Create your models here.

import os

# Stored aadhar card in form of user_name_aadhar.jpeg
def upload_aadhar(instance, filename):
    ext = filename.split('.')[-1]  # get file extension
    filename = f"{instance.name}_aadhar.{ext}"
    return os.path.join("uploads/employee_documents/aadhar", filename) 


# Stored pan card in form of user_name_pan.jpeg
def upload_pan(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{instance.name}_pan.{ext}"
    return os.path.join("uploads/employee_documents/pan", filename)

# Stored Salary Slip in form of user_name_salary.jpeg
def upload_salary_slip(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{instance.name}_salary-slip.{ext}"
    return os.path.join("uploads/employee_documents/salary_slip", filename)

def upload_employee_image(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{instance.name}_employee-image.{ext}"
    return os.path.join("uploads/employee_images", filename)


class UserModel(models.Model):
    # Presonal Details
    name = models.CharField(max_length=100)
    father_name = models.CharField(null=True,blank=True)
    dob = models.DateField(null=True,blank=True)
    gender = models.CharField(null=True,blank=True)

    # Contact Details
    email = models.EmailField(unique=True)
    number = models.CharField(null=True,blank=True)
    country = models.CharField(max_length=50,null=True,blank=True)
    state = models.CharField(max_length=50,null=True,blank=True)
    city = models.CharField(max_length=50, null=True, blank=True)
    pincode = models.CharField(max_length=10,null=True,blank=True)
    address = models.CharField(max_length=100,null=True,blank=True)

    # Account Details
    password =  models.CharField(max_length=20,null=True)
    role = models.ForeignKey(user_role, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=50,null=True,blank=True)

    # Professional Details
    total_experience = models.CharField(max_length=50,null=True,blank=True)
    notice_period = models.CharField(max_length=50,null=True,blank=True)
    company_name = models.CharField(max_length=100,null=True,blank=True)
    last_salary = models.CharField(max_length=50,null=True,blank=True)
    salary_slip = models.FileField(upload_to=upload_salary_slip,null=True,blank=True)
    
    # Documents
    aadhar = models.FileField(upload_to=upload_aadhar, blank=True, null=True)
    pan = models.FileField(upload_to=upload_pan, blank=True, null=True)
    employee_image = models.FileField(upload_to=upload_employee_image,blank=True,null=True)
    # Activate Deactivate
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.role})"
    

# --------------------- Student Enquiry Model ---------------------


# Stored aadhar card in form of user_name_aadhar.jpeg
def Enq_student_upload_aadhar(instance, filename):
    ext = filename.split('.')[-1]  # get file extension
    filename = f"{instance.name}_aadhar.{ext}"
    return os.path.join("uploads/enquiry_students_documents/enq_student_aadhar", filename) 


# Stored pan card in form of user_name_pan.jpeg
def Enq_student_upload_pan(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{instance.name}_pan.{ext}"
    return os.path.join("uploads/enquiry_students_documents/enq_student_aadhar", filename)


class student_enquiry_model (models.Model):

    # Presonal Details
    name = models.CharField(max_length=100)
    father_name = models.CharField(null=True,blank=True)
    dob = models.DateField(null=True,blank=True)
    gender = models.CharField(null=True,blank=True)

    # Contact Details
    email = models.EmailField(max_length=254,unique=True,null=True, blank=True)
    number = models.CharField(null=True,blank=True)
    country = models.CharField(max_length=50,null=True,blank=True)
    state = models.CharField(max_length=50,null=True,blank=True)
    city = models.CharField(max_length=50,null=True,blank=True)
    pincode = models.CharField(max_length=10,null=True,blank=True)
    address = models.CharField(max_length=100,null=True,blank=True)

    # Educational Details
    education = models.CharField(max_length=50,null=True,blank=True)
    school = models.CharField(max_length=50,null=True,blank=True)
    university = models.CharField(max_length=100,null=True,blank=True)
    collage = models.CharField(max_length=100,null=True,blank=True)

    # Professional Details
    status = models.CharField(max_length=50,null=True,blank=True)

    # Enquiry Details
    course = models.ForeignKey(Courses,on_delete=models.SET_NULL,null=True,blank=True)
    enquiry_taken_by = models.CharField(max_length=200,null=True,blank=True)
    remark = models.TextField(max_length=500,null=True,blank=True)

    # Directors Meeting & Demo Status
    director_meeting = models.BooleanField(default=False)
    # demo_class = models.CharField(max_length=100,null=True,blank=True)
    # demo_class_course = models.ForeignKey(Courses,on_delete=models.SET_NULL,null=True,blank=True)
    # demo_class_date = models.DateField(null=True,blank=True)
    # demo_class_feedback = models.CharField(max_length=200,null=True,blank=True)

    # Documents
    # aadhar = models.FileField(upload_to=Enq_student_upload_aadhar, blank=True, null=True)
    # pan = models.FileField(upload_to=Enq_student_upload_pan, blank=True, null=True)

    # is_read = models.BooleanField(default=False)  # ✅ new
    is_recent = models.BooleanField(default=True)  # ✅ Add this field
    # created_at = models.DateTimeField(auto_now_add=True)
    addmission = models.BooleanField(default=False)# ✅ Add this field
    
    def __str__(self):
        return f"{self.name} ({self.course})"
    


class TrainersClassSchedule(models.Model):
    SCHEDULE_CHOICES = [
        ('MWF', 'Monday - Wednesday - Friday'),
        ('TTS', 'Tuesday - Thursday  Saturday'),
        ('REGULAR', 'Regular'),
        ('MTTF', 'Monday - Tuesday - Thursday - Friday'),
    ]


    className = models.CharField(max_length=50)
    startingTime = models.TimeField(null=True)
    endingTime = models.TimeField(null=True)
    startingDate = models.DateField(null=True)
    class_schedule = models.CharField(
        max_length=10,
        choices=SCHEDULE_CHOICES,
        default='REGULAR'
    )


    def __str__(self):
        return f"{self.className}"