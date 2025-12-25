import os
from django.shortcuts import render,redirect,HttpResponse
from django.shortcuts import redirect, get_object_or_404
from .models import UserModel,student_enquiry_model,TrainersClassSchedule
from SuperAdminsApp.models import user_role,Courses
from django.contrib import messages
from django.db.models import Q


# Create your views here.

def register_staff(request):
    roles = user_role.objects.all()

    if request.method == "POST":
        Name = request.POST.get("name")
        Email = request.POST.get("email")
        Father_name = request.POST.get("father_name")
        Number = request.POST.get("number")
        Password = request.POST.get("password")
        Confirm_password = request.POST.get("confirm_password")
        DOB = request.POST.get("dob")
        Role = request.POST.get("role")
        role_instance = get_object_or_404(user_role, id=Role)
        Gender = request.POST.get("gender")
        Aadhar = request.FILES.get("aadhar")
        Pan = request.FILES.get("pan")

        Country = request.POST.get('country')
        State = request.POST.get('state')
        City = request.POST.get('city')
        Pincode = request.POST.get('pincode')
        Address = request.POST.get('address')
        Status = request.POST.get('status')
        Total_experience = request.POST.get('total_experience')if Status == "Experienced" else None
        Notice_period = request.POST.get('notice_period')if Status == "Experienced" else None
        Company_name = request.POST.get('company_name')if Status == "Experienced" else None
        Last_salary = request.POST.get('last_salary')if Status == "Experienced" else None
        Salary_slip = request.FILES.get('salary_slip')if Status == "Experienced" else None

        if Password==Confirm_password :
            print("Password is correct..........!")

            UserModel.objects.create(
                name=Name,
                email=Email,
                father_name=Father_name,
                number=Number,
                password=Password,
                dob = DOB,
                role=role_instance ,
                gender=Gender,
                aadhar=Aadhar,
                pan=Pan,
                country=Country,
                state=State,
                city=City,
                pincode=Pincode,
                address=Address,
                # Professional details
                status=Status,
                total_experience=Total_experience,
                notice_period=Notice_period,
                company_name=Company_name,
                last_salary=Last_salary,
                salary_slip=Salary_slip,
            )
            return redirect("staff_login")

        else:
            print("Password does not match !!!!!!!!!!!!!!!!!!!!!!!")

        # return redirect("adminpage")  # change to your page name

    return render(request, "staff_registration.html", {"roles": roles})

# ------------------------------------------------------------ Student Enquiry :- Create,Delete, Activate, Deactivate Section ---------------------------------------------------------------

def student_enquiry (request):
    courses_obj = Courses.objects.all()
    enquiry_student_obj = student_enquiry_model.objects.all()
    employee_obj = UserModel.objects.all()

    if request.method == "POST":

        # Personal Details
        Name = request.POST.get("name")
        Father_name = request.POST.get("father_name")
        DOB = request.POST.get("dob")
        Gender = request.POST.get("gender")

        # Contact Details
        Email = request.POST.get("email")
        Number = request.POST.get("number")
        Country = request.POST.get("country")
        State = request.POST.get("state")
        City = request.POST.get("city")
        Pincode = request.POST.get("pincode")
        Address = request.POST.get("address")

        # Educational Details
        Education = request.POST.get("education")
        School = request.POST.get("school")
        University = request.POST.get("university")
        Collage = request.POST.get("collage")

        # Professional Details
        Status = request.POST.get("status")

        # Enquiry Details
        Course = request.POST.get("course")
        course_instance = get_object_or_404(Courses, id=Course)
        emquiry_take_by_instance = request.POST.get("enquiry_taken_by")
        # remark_instance = request.POST.get("remark")

        # director's Meeting & Demo status
        # -------------------------------

        # Documents
        # Aadhar = request.FILES.get("aadhar")
        # Pan = request.FILES.get("pan")

        student_enquiry_model.objects.create(
            
            # Personal Details
            name=Name,
            father_name=Father_name,
            dob=DOB,
            gender=Gender,

            # Contact Details
            email=Email,
            number=Number,
            country=Country,
            state=State,
            city=City,
            pincode=Pincode,
            address=Address,

            # Educational Details
            education=Education,
            school=School,
            university=University,
            collage=Collage,

            # Professional Details
            status=Status,

            # Enquiry Details
            course=course_instance,
            enquiry_taken_by = emquiry_take_by_instance,
            # remark = remark_instance

            # director's Meeting & Demo status
            # -------------------------------

            # Documents
            # aadhar=Aadhar,
            # pan=Pan,

            # remark & is_read
            # is_read = False,
            remark = "",
            is_recent=True,
        )

        return HttpResponse("<h1>Successfully</h1>")
    
    context = {
        "courses": courses_obj,
        "data" : enquiry_student_obj,
        'employee_obj':employee_obj
        } 
    
    return render(request, "student_enquiry.html", context)


def Delete_student_enquiry (request,id):   
    try:
        student_emquiry = student_enquiry_model.objects.get(pk=id)
        student_emquiry.delete()
    except student_enquiry_model.DoesNotExist:
        messages.error(request,"student_enquiry Does not exist")
    return redirect("student_enquiry_table")


def activate_student_enquiry(request,id):
    student_enquiry = get_object_or_404(student_enquiry_model,id=id)
    student_enquiry.director_meeting = True
    student_enquiry.save()
    Data = student_enquiry_model.objects.all()
    return redirect("student_enquiry_table")


def deactivate_student_enquiry(request,id):
    student_enquiry = get_object_or_404(student_enquiry_model,id=id)
    student_enquiry.director_meeting = False
    student_enquiry.save()
    Data = student_enquiry_model.objects.all()
    return redirect("student_enquiry_table")


# ------------------------------------------------------------ Login Employee And Show Different Pannel Based on his Role ---------------------------------------------------------------

# def staff_login (request):
#     roles = user_role.objects.all()

#     if request.method == "POST" :
#         login_email = request.POST.get("email")
#         login_password = request.POST.get("password")
        
#         employee_login = UserModel.objects.filter(email=login_email).first()
#         employe_role = employee_login.role.role.strip().lower()
#         print(f"Employee Role in Database :- {employe_role}")

#         if employee_login :
#             messages.success(request,"Email is in the database")

#             if employee_login.is_active:
#                 messages.success(request,"You are Verified")

#                 if employe_role == "administrator" or employe_role == "full-stack developer":
#                     return redirect('sub_admin')
                
#                 elif employe_role == "councillor":
#                     return redirect('councillor_pannel')
                
#                 else:
#                     return HttpResponse("<h1>Your Pannel Created Soon</h1>")
#             else:
#                 messages.error(request,"You are in Authentication process..")
                
#         else:
#             messages.error(request,"Email does not exist in database")
    
#     return render (request,"staff_login.html",{'roles':roles})

def staff_login(request):
    if request.method == "POST":
        login_email = request.POST.get("email")
        login_password = request.POST.get("password")

        employee_login = UserModel.objects.filter(
            email=login_email,
            password=login_password
        ).first()

        if employee_login:
            if employee_login.is_active:

                # ✅ SAVE USER ID IN SESSION
                request.session['employee_id'] = employee_login.id

                role = employee_login.role.role.strip().lower()

                if role in ["administrator", "full-stack developer"]:
                    return redirect('sub_admin')

                elif role == "councillor":
                    return redirect('councillor_pannel')
                elif role == "trainer":
                    return redirect('trainersdashboard')
                else:
                    return HttpResponse("Panel coming soon")

            else:
                messages.error(request, "Account not active")
        else:
            messages.error(request, "Invalid credentials")

    return render(request, "staff_login.html")


# ------------------------------------------------------------------ Administrator Pannel Section Start --------------------------------------------------------------

def Sub_admin (request):

    context = {
        "show_student_enquiry" : False,
        }
    return render (request,"sub_adminpannel.html",context)


def student_enquiry_table (request):
    enquiry_student_obj = student_enquiry_model.objects.all()
    employee_obj = UserModel.objects.all()
   
    context = {
        "data" : enquiry_student_obj,
        "show_student_enquiry": True,
        'show_roles': False,
        'show_employees': False,
        'show_courses':False,   
        'employee_obj':employee_obj
        }
    return render(request,"sub_adminpannel.html",context)


# ---------------------------------------------------- Councillor Section -------------------------------------------------------------------------------------
# def councillor_pannel(request):
#     context = {
#         "recent_enquiry": False,
#         "superadmin_student_enquiry": False,
#         "show_enroll_student" : False,
#         "data": []
#     }
#     return render (request,"councillor.html",context)
from .utils import get_logged_employee

def councillor_pannel(request):
    employee = get_logged_employee(request)

    if not employee:
        return redirect('staff_login')

    context = {
        "employee": employee,
        "recent_enquiry": False,
        "show_enroll_student": False,
        "data": []
    }
    return render(request, "councillor.html", context)



def councillor_pannel_student_recent_enquiry(request):
    data = student_enquiry_model.objects.filter(is_recent=True)
    if data.exists():
        # print(f"This is the number of Value :-{data}")
        # print(f"Number of Unread count :-{unread_count}")

        context = {
            "recent_enquiry": True,
            "data":data
        }
        return render(request, "councillor.html", context)
    
    else:   
        print("Else work Kar Raha hai Bahi....../////////////////////!")
        context = {
            "recent_enquiry": False,
            "data":data
        }
        return render(request, "councillor.html", context)

def councillor_pannel_student_enquiry(request):
    data = student_enquiry_model.objects.filter(is_recent=False,addmission=False)
    if data.exists():

        context = {
            "show_student_enquiry": True,
            "data":data
        }
        return render(request, "councillor.html", context)
    
    else:   
        print("Else work Kar Raha hai Bahi....../////////////////////!")
        context = {
            "show_student_enquiry": False,
            "data":data
        }
        return render(request, "councillor.html", context)

def councillor_pannel_enroll_student(request):
    addmission_done_student = student_enquiry_model.objects.filter(addmission=True)
    if addmission_done_student.exists():
        print("IF WORKING HERE >>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
        context = {
            "show_enroll_student" : True,
            "data" : addmission_done_student,
        }
    else:
        print("ELSE WORKING HERE >>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
        context = {
            "show_enroll_student" : False,
            "data" : addmission_done_student,
        }
    return render (request,"councillor.html",context)

# def read_student_enquiry(request,id):
#     student_enquiry = get_object_or_404(student_enquiry_model,id=id)
#     student_enquiry.is_read = True
#     student_enquiry.save()
#     Data = student_enquiry_model.objects.all()
#     return redirect("councillor_pannel")


# def unread_student_enquiry(request,id):
#     student_enquiry = get_object_or_404(student_enquiry_model,id=id)
#     student_enquiry.is_read = False
#     student_enquiry.save()
#     Data = student_enquiry_model.objects.all()
#     return redirect("councillor_pannel")


def add_remark(request, id):
    enquiry = get_object_or_404(student_enquiry_model, id=id)

    if request.method == "POST":
        remark_text = request.POST.get("remark")
        enquiry.remark = remark_text
        # enquiry.is_read = True
        enquiry.is_recent = False
        enquiry.save()
        return redirect('councillor_pannel_student_recent_enquiry')  # go back to recent enquiries


def check_addmission(request):
    addmission_done_student = student_enquiry_model.objects.filter(addmission=True)
    context = {
        "show_addmission_student" : True,
        "data" : addmission_done_student,
    }
    return render (request,"councillor.html",context)


def addmission_done(request,id):
    student_addmission = get_object_or_404(student_enquiry_model,id=id)
    student_addmission.addmission = True
    student_addmission.save()
    Data = student_enquiry_model.objects.all()
    return redirect ("councillor_pannel_student_enquiry")


def addmission_not_done(request,id):
    student_addmission = get_object_or_404(student_enquiry_model,id=id)
    student_addmission.addmission = False
    student_addmission.save()
    Data = student_enquiry_model.objects.all()
    return redirect ("councillor_pannel_student_enquiry")








#=====================================================================
# Trainer Dashboard
#=====================================================================
def trainersDashboard(request):
    classes = TrainersClassSchedule.objects.all().order_by('-startingDate', 'startingTime')
    context = {'classes':classes}
    return render(request,'trainer.html',context)

def addingClass(request):
    
    # if request.method == "POST":
    #     trainerObj = TrainersClassSchedule()
    #     trainerObj.className = request.POST['class_name']
    #     trainerObj.startingTime = request.POST['class_starting_Time']
    #     trainerObj.endingTime = request.POST['class_Ending_Time']
    #     trainerObj.startingDate = request.POST['class_Starting_Date']
    #     trainerObj.save()
    #     messages.success(request,"Class Added Successfully")
    #     return redirect('trainersdashboard')
    # else:
    #     return render(request,'staffPortal/Trainer_dashboard.html')

    if request.method == "POST":
        className = request.POST.get('class_name')
        startingTime = request.POST.get('class_starting_Time')
        endingTime = request.POST.get('class_Ending_Time')
        startingDate = request.POST.get('class_Starting_Date')
        schedule = request.POST.get('class_schedule')

        # ❌ invalid time
        if startingTime >= endingTime:
            messages.error(request, "Ending time must be greater than starting time.")
            return redirect("trainersdashboard")

        # ✅ Proper overlap check
        conflict = TrainersClassSchedule.objects.filter(
            class_schedule=schedule,
            startingTime__lt=endingTime,   # existing start < new end
            endingTime__gt=startingTime    # existing end > new start
        ).exists()

        if conflict:
            messages.error(
                request,
                "This time slot is already occupied. Please choose a different time."
            )
            return redirect("trainersdashboard")

        # ✅ Save
        TrainersClassSchedule.objects.create(
            className=className,
            startingTime=startingTime,
            endingTime=endingTime,
            startingDate=startingDate,
            class_schedule=schedule
        )

        messages.success(request, "Class added successfully")
        return redirect("trainersdashboard")
    
    return render(request,'trainer.html')
        

# def edit_class(request):
#     """
#     Update a TrainersClassSchedule object. Expects POST with:
#       - eid (id)
#       - class_name
#       - class_starting_Time
#       - class_Ending_Time
#       - class_Starting_Date
#     Redirects to 'trainerdashboard' after success/error.
#     """
#     if request.method != "POST":
#         messages.error(request, "Invalid request method for editing class.")
#         return redirect('trainerdashboard')
    
#     class_id = request.POST.get('eid')
#     if not class_id:
#         messages.error(request, "Class id missing.")
#         return redirect('trainerdashboard')
#     # fetch instance or 404
#     try:
#         cls = get_object_or_404(TrainersClassSchedule, id =int(class_id))
#     except (ValueError,TypeError):
#         messages.error(request, "Invalid class id")
#         return redirect("trainersdashboard")
#     # read fields from POST; use .get() to avoid KeyError
#     class_name = request.POST.get('class_name','').strip()
#     starting_time = request.POST.get('class_starting_Time','').strip()
#     ending_time = request.POST.get('class_Ending_Time',"").strip()
#     starting_date = request.POST.get('class_Starting_Date','').strip()

#      # Basic validation (expand as needed)
#     if not class_name:
#         messages.error(request, "Class name cannot be empty.")
#         return redirect('trainerdashboard')

#     # assign and save
#     cls.className = class_name
#     cls.startingTime = starting_time
#     cls.endingTime = ending_time
#     cls.startingDate = starting_date
#     cls.save()
#     messages.success(request,"class Updated successfully")
#     return redirect("trainersdashboard")



def delete_class(request):
    """
    Show confirmation (GET). Perform deletion on POST and redirect.
    """
    class_id = request.GET.get('eid')
    
    if not class_id:
        messages.error(request,"Invalid class Id")
        return redirect("delete_class")
    try:
        cls = get_object_or_404(TrainersClassSchedule, id=class_id)
        cls.delete()
        messages.success(request,"class deleted successfully")
    except TrainersClassSchedule.DoesNotExist:
        messages.error(request, "class Not Found.")

    return redirect('trainersdashboard')


def edit_class(request):
    # ===================== GET =====================
    if request.method == "GET":
        class_id = request.GET.get('eid')
        if not class_id:
            messages.error(request, "No class id provided.")
            return redirect('trainerdashboard')

        cls = get_object_or_404(TrainersClassSchedule, id=class_id)
        return render(request, 'trainer.html', {'cls': cls})

    # ===================== POST =====================
    if request.method == "POST":
        class_id = request.POST.get('eid')
        if not class_id:
            messages.error(request, "Missing class id.")
            return redirect('trainersdashboard')

        cls = get_object_or_404(TrainersClassSchedule, id=class_id)

        # 🔹 Read inputs safely
        class_name = request.POST.get('class_name', '').strip()
        stime = request.POST.get('class_starting_Time', '').strip()
        etime = request.POST.get('class_Ending_Time', '').strip()
        sdate = request.POST.get('class_Starting_Date', '').strip()
        schedule = request.POST.get('class_schedule', '').strip()

        # 🔹 Use old values if fields are empty
        new_class_name = class_name if class_name else cls.className
        new_stime = stime if stime else cls.startingTime
        new_etime = etime if etime else cls.endingTime
        new_sdate = sdate if sdate else cls.startingDate
        new_schedule = schedule if schedule else cls.class_schedule

        # 🔴 Time validity check
        if new_stime >= new_etime:
            messages.error(request, "Ending time must be greater than starting time.")
            return redirect(f"{request.path}?eid={cls.id}")

        # 🔴 Overlap check (exclude current class)
        conflict = TrainersClassSchedule.objects.filter(
            class_schedule=new_schedule,
            startingTime__lt=new_etime,
            endingTime__gt=new_stime
        ).exclude(id=cls.id).exists()

        if conflict:
            messages.error(
                request,
                "This time slot is already occupied. Please choose a different time."
            )
            return redirect(f"{request.path}?eid={cls.id}")

        # ✅ Apply updates
        cls.className = new_class_name
        cls.startingTime = new_stime
        cls.endingTime = new_etime
        cls.startingDate = new_sdate
        cls.class_schedule = new_schedule

        cls.save()

        messages.success(request, "Class updated successfully.")
        return redirect('trainersdashboard')
    
    return render(request,'trainer.html')