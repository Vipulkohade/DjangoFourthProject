from django.shortcuts import render,redirect,get_object_or_404,HttpResponse
from .models import user_login,user_role,Courses
from django.contrib import messages
from StaffRegistrationApp.models import UserModel,student_enquiry_model
from django.db.models import Q
from django.views.decorators.cache import never_cache,cache_control
from functools import wraps

# -------------- Create your views here. --------------


# Check Login Decorator

# def login_required_custom(view_func):
#     @wraps(view_func)
#     def wrapper(request, *args, **kwargs):
#         if not request.session.get('id'):
#             return redirect('login')   # Redirect if not logged in
#         return view_func(request, *args, **kwargs)
#     return wrapper

def home_page(request):
    return render (request,"home_page.html")



def login_required_custom(view_func):
    @wraps(view_func)
    @never_cache
    @cache_control(no_cache=True, must_revalidate=True, no_store=True)  # prevent caching
    def wrapper(request, *args, **kwargs):
        if not request.session.get('id'):   # session check
            return redirect('login')
        if request.session:
            return view_func(request, *args, **kwargs)
    return wrapper


# -------------- Login, Superadmin, Logout . --------------

# Login Page
def Login_page (request):
    if request.method == "POST" :
        print("POST method..................!")
        Email = request.POST.get("email") 
        Password = request.POST.get("password")

        try:
            user = user_login.objects.get( email=Email,password=Password)
            request.session['id']=user.id
            request.session['email']=user.email
            messages.success(request,"Login Successully")
            return redirect ("adminpage")
        
        except user_login.DoesNotExist:
            messages.error(request,"Invalid Email or Password")
        
    return render (request,'login_form.html')


# Superadmin Page
# @login_required_custom

# def Superadmin_page (request):
#     Data = UserModel.objects.all()
#     unread_count = student_enquiry_model.objects.filter(is_recent=True).count()

#     print(f"Dattatatattatttatta :-----------{unread_count}")

#     Superadmin_email = request.session.get('email')
#     print(f"Superadmin Email ID :- {Superadmin_email}")

#     context = {
#         'data':Data,
#         'show_roles': False,
#         'show_employees': False,
#         'show_student_enquiry':False,
#         'unread_count':unread_count
#         }
    
#     return render (request,'admin_page.html',context)

@login_required_custom
def Superadmin_page(request):
    

    context = {
        # flags (ALL OFF)
        "show_roles": False,
        "show_employees": False,
        "show_courses": False,
        "show_student_enquiry": False,
        "recent_enquiry": False,
        "show_addmission_student": False,

        # empty data
        "data": []
    }
    return render(request, "admin_page.html", context)



# Changed
# def Superadmin_page(request):
#     context = {
#         "roles": user_role.objects.all(),
#         "employees": UserModel.objects.all(),
#         "courses": Courses.objects.all(),
#         "student_enquiries": student_enquiry_model.objects.all(),
#     }
#     return render(request, "admin_page.html", context)


# Logout

def logout (request):
    request.session.flush()
    messages.success(request, "You have been logged out.")
    return redirect ("login")


# -------------- Role Section :- Create, Update, Delete . --------------


# Role Page
@login_required_custom

def role(request):
    Data = user_role.objects.all()
    submit = False
    
    if request.method == "POST":
        Role = request.POST.get("role")
        if Role:
            user_role.objects.create(role=Role)
            return redirect("Role")
        submit = True

    context = {
        'data': Data,
        'show_roles': True,
        'show_employees': False,
        'submit':submit,
        'show_student_enquiry':False
        }
    
    return render(request, 'admin_page.html',context)


# Update role
@login_required_custom

def Update_role(request, id):
    roles = user_role.objects.all().order_by('-id')
    
    try:
        role_obj = user_role.objects.get(pk=id)
        if request.method == "POST":
            update_role = request.POST.get('role')
            if update_role:
                role_obj.role = update_role
                role_obj.save()
                messages.success(request, "Role updated successfully.")
                return redirect("Role")
            else:
                messages.error(request, "Role name cannot be empty.")
        else:
            pass

    except user_role.DoesNotExist:
        messages.error(request, "Role not found.")
        
    except Exception as e:
        messages.error(request, f"An unexpected error occurred: {str(e)}")

    context = {
        'data': roles,
        'update_role':role_obj,
        'show_roles': True,
        'show_employees': False,
        'show_student_enquiry':False
        }
    
    return render(request, 'admin_page.html',context)


# Delete role
@login_required_custom

def Delete_role(request, id):
    try:
        delete_role = user_role.objects.get(pk=id)
        delete_role.delete()
        messages.success(request, "Role deleted successfully.")
    except user_role.DoesNotExist:
        messages.error(request, "Role not found.")

    return redirect("Role")

# -------------- Employee Section :- Employees Data & Employees Search Bar, Update, Delete . --------------


# Employees Data and employees Seach Bar
@login_required_custom

def EmployeeTable (request):
    Data = UserModel.objects.all()
    query = request.GET.get("q")  # Get search input

    if query:
        Data = Data.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(role__role__icontains=query)
        )

    context = {
        'data':Data,
        'show_roles': False,
        'show_employees': True,
        "query": query,
        'show_student_enquiry':False
        }
    
    return render (request,"admin_page.html", context)


# Update Employee
@login_required_custom

def Update_employee (request,id):
    roles = user_role.objects.all()
    Data = UserModel.objects.all()
    employee_obj = UserModel.objects.get(pk=id)

    if request.method == "POST":

        update_name = request.POST.get('name')
        update_Fathers_name = request.POST.get('father_name')
        update_dob = request.POST.get('dob')
        update_gender = request.POST.get('gender')
        update_email = request.POST.get('email')
        update_number = request.POST.get('number')
        update_password = request.POST.get('password')
        update_role = request.POST.get('role')
        update_country = request.POST.get('country')
        update_state = request.POST.get('state')
        update_city = request.POST.get('city')
        update_pincode = request.POST.get('pincode')
        update_address = request.POST.get('address')
        update_status = request.POST.get('status')
        update_total_experience = request.POST.get('total_experience')
        update_notice_period = request.POST.get('notice_period')
        update_company_name = request.POST.get('company_name')
        update_last_salary = request.POST.get('last_salary')
        update__salary_slip = request.FILES.get('salary_slip')
        update_aadhar = request.FILES.get('aadhar')
        update_pan = request.FILES.get('pan')
        
        if update_name :
            employee_obj.name = update_name
        if update_Fathers_name :
            employee_obj.father_name = update_Fathers_name
        if update_dob :
            employee_obj.dob = update_dob
        if update_email :
            employee_obj.email = update_email
        if update_number :
            employee_obj.number = update_number
        if update_gender :
            employee_obj.gender = update_gender
        if update_address :
            employee_obj.address = update_address
        if update_role:
            role_obj = user_role.objects.get(pk=update_role)
            employee_obj.role = role_obj
        if update_country:
            employee_obj.country = update_country
        if update_state:
            employee_obj.state = update_state
        if update_city :
            employee_obj.city = update_city
        if update_status :
            employee_obj.status = update_status
        if update_aadhar :
            employee_obj.aadhar = update_aadhar
        if update_pan :
            employee_obj.pan = update_pan
        if update_total_experience :
            employee_obj.total_experience = update_total_experience
        if update_notice_period :
            employee_obj.notice_period = update_notice_period
        if update_company_name :
            employee_obj.company_name = update_company_name
        if update_last_salary :
            employee_obj.last_salary = update_last_salary
        if update__salary_slip:
            employee_obj.salary_slip = update__salary_slip

        employee_obj.save()

        return redirect ("Table")
        
    context = {
        'data':Data,
        'show_roles': False,
        'show_employees': True,
        "employee": employee_obj,
        "roles": roles,
        'show_student_enquiry':False
        }
    
    return render (request,"staff_registration.html",context)


# Delete Employee
@login_required_custom

def Delete_employee (request,id):   
    try:
        employee = UserModel.objects.get(pk=id)
        employee.delete()
    except UserModel.DoesNotExist:
        messages.error(request,"Emolpyee Does not exist")
    return redirect("Table")


# -------------- Activate Dactivate Section :-  Activate, Deactivate . --------------

# Activate Employee
@login_required_custom

def activate_employees(request,id):
    User = get_object_or_404(UserModel,id=id)
    User.is_active = True
    User.save()
    Data = UserModel.objects.all()
    return redirect("Table")


# Deactivate Employee
@login_required_custom

def deactivate_employees(request,id):
    user_obj = get_object_or_404(UserModel,id=id)
    user_obj.is_active = False
    user_obj.save()
    Data = UserModel.objects.all()
    return redirect("Table")


# -------------- Courses Section :-  Add, Update, Delete . --------------

# Add Course
@login_required_custom

def Add_courses (request):
    Data = Courses.objects.all()

    if request.method == 'POST':
        course_obj = request.POST.get('course')

        if course_obj :
            Courses.objects.create(
                course = course_obj
            )
    
    context = {
        'data':Data,
        'show_roles': False,
        'show_employees': False,
        'show_courses':True,
        'show_student_enquiry':False
        }
    
    return render (request,'admin_page.html',context)


# Update Course
@login_required_custom

def Update_course(request, id):
    course = Courses.objects.all().order_by('-id')

    try:
        course_obj = Courses.objects.get(pk=id)
        if request.method == "POST":
            update_course = request.POST.get('course')
            if update_course:
                course_obj.course = update_course
                course_obj.save()
                messages.success(request, "Course updated successfully.")
                return redirect("courses")
            else:
                messages.error(request, "Role name cannot be empty.")

    except Courses.DoesNotExist:
        messages.error(request, "Course not found.")
            
    except Exception as e:
        messages.error(request, f"An unexpected error occurred: {str(e)}")

    context = {
        'data': course,
        'update_course':course_obj,
        'show_roles': False,
        'show_employees': False,
        'show_courses':True,
        'show_student_enquiry':False
        }
    
    return render(request, 'admin_page.html',context)


# Delete Course
@login_required_custom

def Delete_course(request, id):

    try:
        delete_course = Courses.objects.get(pk=id)
        delete_course.delete()
        messages.success(request, "Course deleted successfully.")
    except Courses.DoesNotExist:
        messages.error(request, "Course not found.")
        
    return redirect("courses")


# -------------- Student Enquiry Section :- Meeting Done, Not Don,--------------

def superadmin_student_enquiry_table (request):
    enquiry_student_obj = student_enquiry_model.objects.all()

    context = {
        "data" : enquiry_student_obj,
        "show_student_enquiry": True,
        'show_roles': False,
        'show_employees': False,
        'show_courses':False,
        }
    return render(request,"admin_page.html",context)

def Delete_superadmin_student_enquiry (request,id):   
    try:
        student_emquiry = student_enquiry_model.objects.get(pk=id)
        student_emquiry.delete()
    except student_enquiry_model.DoesNotExist:
        messages.error(request,"student_enquiry Does not exist")
    return redirect("superadmin_student_enquiry_table")


def superadmin_activate_student_enquiry(request,id):
    student_enquiry = get_object_or_404(student_enquiry_model,id=id)
    student_enquiry.director_meeting = True
    student_enquiry.save()
    Data = student_enquiry_model.objects.all()
    return redirect("Superadmin_student_enquiry")

def superadmin_deactivate_student_enquiry(request,id):
    student_enquiry = get_object_or_404(student_enquiry_model,id=id)
    student_enquiry.director_meeting = False
    student_enquiry.save()
    Data = student_enquiry_model.objects.all()
    return redirect("Superadmin_student_enquiry")

def superadmin_student_addmission_done(request,id):
    student_enquiry = get_object_or_404(student_enquiry_model,id=id)
    student_enquiry.addmission = True
    student_enquiry.save()
    Data = student_enquiry_model.objects.all()
    return redirect("Superadmin_student_enquiry")

def superadmin_student_addmission_not_done(request,id):
    student_enquiry = get_object_or_404(student_enquiry_model,id=id)
    student_enquiry.addmission = False
    student_enquiry.save()
    Data = student_enquiry_model.objects.all()
    return redirect("Superadmin_student_enquiry")


# Recent Enquiry Section


def Superadmin_recent_student_enquiry(request):
    data = student_enquiry_model.objects.filter(is_recent=True)
    if data.exists():
        # print(f"This is the number of Value :-{data}")
        # print(f"Number of Unread count :-{unread_count}")

        context = {
            "recent_enquiry": True,
            "data":data
        }
        return render(request, "admin_page.html", context)
    
    else:   
        print("Else work Kar Raha hai Bahi....../////////////////////!")
        context = {
            "recent_enquiry": False,
            "data":data
        }
        return render(request, "admin_page.html", context)
    


def Superadmin_student_enquiry(request):
    data = student_enquiry_model.objects.filter(is_recent=False,addmission=False)
    if data.exists():

        context = {
            "superadmin_student_enquiry": True,
            "data":data
        }
        return render(request, "admin_page.html", context)
    
    else:   
        print("Else work Kar Raha hai Bahi....../////////////////////!")
        context = {
            "superadmin_student_enquiry": False,
            "data":data
        }
        return render(request, "admin_page.html", context)



def Superadmin_addmission_done_student(request):
    data = student_enquiry_model.objects.filter(remark__isnull=False,is_recent=False)

    context = {
        "show_student_enquiry": True,
        "data": data
    }
    return render(request, "admin_page.html", context)


def superadmin_add_remark(request, id):
    enquiry = get_object_or_404(student_enquiry_model, id=id)

    if request.method == "POST":
        remark_text = request.POST.get("remark")
        enquiry.remark = remark_text
        # enquiry.is_read = True
        enquiry.is_recent = False
        enquiry.save()
        return redirect('Superadmin_recent_student_enquiry')  # go back to recent enquiries


def superadmin_enroll_student(request):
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
    return render (request,"admin_page.html",context)


# def superadmin_activate_student_addmission(request,id):
#     student_addmission = get_object_or_404(student_enquiry_model,id=id)
#     student_addmission.addmission = True
#     student_addmission.save()
#     Data = student_enquiry_model.objects.all()
#     return HttpResponse("<h1>Success addmission is true<h1/>")


# def superadmin_deactivate_student_addission(request,id):
#     student_addmission = get_object_or_404(student_enquiry_model,id=id)
#     student_addmission.addmission = False
#     student_addmission.save()
#     Data = student_enquiry_model.objects.all()
#     return HttpResponse("<h1>Success addmission is False<h1/>")

# -------------- Search Bar Section  :- Mannual Search Bar, Live Search Bar . --------------


# from django.http import JsonResponse
# from django.db.models import Q

# def search_employees(request):
#     query = request.GET.get("q", "")
#     employees = UserModel.objects.all()

#     if query:
#         employees = employees.filter(
#             Q(name__icontains=query) |
#             Q(email__icontains=query) |
#             Q(role__role__icontains=query)   # if Role is FK
#         )

#     data = []
#     for emp in employees:
#         data.append({
#             "id": emp.id,
#             "name": emp.name,
#             "email": emp.email,
#             "role": emp.role.role if emp.role else "",
#         })

#     return JsonResponse({"employees": data})