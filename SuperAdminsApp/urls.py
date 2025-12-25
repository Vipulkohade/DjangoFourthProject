from django.urls import path
from . import views

urlpatterns = [
    
    path("",views.home_page,name="home_page"),

# -------------- Login, Superadmin, Logout . --------------
    path('adminlogin/',views.Login_page,name='login'),
    path('adminpage/',views.Superadmin_page,name='adminpage'),
    path('logout',views.logout,name="logout"),


# -------------- Role Section :- Create, Update, Delete . --------------
    path('Role/',views.role,name='Role'),
    path('update/<int:id>',views.Update_role,name="update_role"),
    path('delete/<int:id>',views.Delete_role,name="delete_role"),


# -------------- Employee Section :- Update, Delete . --------------
    path('employee_table/',views.EmployeeTable,name="Table"),
    path('Update_employee/<int:id>',views.Update_employee,name='Update_employee'),
    path('Delete_employee/<int:id>',views.Delete_employee,name='Delete_employee'),


# -------------- Activate Dactivate Section :-  Activate, Deactivate . --------------
    path('activate/<int:id>/',views.activate_employees,name='activate'),
    path('deactivate/<int:id>/',views.deactivate_employees,name='deactivate'),


# -------------- Course Section :-  Create, Update, Delete . --------------
    path('courses/',views.Add_courses,name='courses'),
    path('update_courses/<int:id>',views.Update_course,name='update_course'),
    path('delete_courses/<int:id>',views.Delete_course,name='delete_course'),

# -------------- Student Enquiry Section :-  Create, Update, Delete . --------------
    path('superadmin_student_enquiry_table/',views.superadmin_student_enquiry_table,name="superadmin_student_enquiry_table"),
    path('Delete_superadmin_student_enquiry/<int:id>',views.Delete_superadmin_student_enquiry,name="Delete_superadmin_student_enquiry"),
    path('activate_student_enquiry/<int:id>',views.superadmin_activate_student_enquiry,name="superadmin_activate_student_enquiry"),
    path('deactivate_student_enquiry/<int:id>',views.superadmin_deactivate_student_enquiry,name="superadmin_deactivate_student_enquiry"),



    path('Superadmin_recent_student_enquiry/',views.Superadmin_recent_student_enquiry,name="Superadmin_recent_student_enquiry"),
    path('Superadmin_addmission_done_student/',views.Superadmin_addmission_done_student,name="Superadmin_addmission_done_student"),

    path('superadmin_add_remark/<int:id>',views.superadmin_add_remark,name="superadmin_add_remark"),
    path('superadmin_enroll_student/',views.superadmin_enroll_student,name="superadmin_enroll_student"),

    path('Superadmin_student_enquiry/',views.Superadmin_student_enquiry,name="Superadmin_student_enquiry"),

    path('superadmin_student_addmission_done/<int:id>/',views.superadmin_student_addmission_done,name="superadmin_student_addmission_done"),
    path('superadmin_student_addmission_not_done/<int:id>/',views.superadmin_student_addmission_not_done,name="superadmin_student_addmission_not_done"),

    # -------------- Search Section . --------------
    # path("search-employees/", views.search_employees, name="search_employees"),
        
]