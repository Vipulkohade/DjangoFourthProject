from django.urls import path
from . import views

urlpatterns = [
    
# -------------- Employee Section :- Form, Login, Administrator. --------------
    path('staff/',views.register_staff,name='staff'),
    path('sub_admin/',views.Sub_admin,name="sub_admin"),
    path('staff_login/',views.staff_login,name='staff_login'),

# -------------- Student Enquiry Section :- Create,Uodate,Delete. --------------
    path('student_enquiry/',views.student_enquiry,name="student_enquiry"),
    path('student_enquiry_table/',views.student_enquiry_table,name="student_enquiry_table"),
    path('Delete_student_enquiry/<int:id>',views.Delete_student_enquiry,name="Delete_student_enquiry"),
    path('activate_student_enquiry/<int:id>',views.activate_student_enquiry,name="activate_student_enquiry"),
    path('deactivate_student_enquiry/<int:id>',views.deactivate_student_enquiry,name="deactivate_student_enquiry"),
    # path("export-excel/", views.export_student_enquiry_excel, name="export_student_enquiry_excel"),

# -------------- Student Enquiry Handel Section :- --------------
    path('add_remark/<int:id>/', views.add_remark, name='add_remark'),
    path('councillor_pannel/', views.councillor_pannel, name='councillor_pannel'),
    path('councillor_pannel_student_recent_enquiry/',views.councillor_pannel_student_recent_enquiry,name='councillor_pannel_student_recent_enquiry'),
    # path('read_student_enquiry/<int:id>',views.read_student_enquiry,name='read_student_enquiry'),
    # path('unread_student_enquiry/<int:id>',views.unread_student_enquiry,name='unread_student_enquiry'),
    path('councillor_pannel_student_enquiry/', views.councillor_pannel_student_enquiry, name='councillor_pannel_student_enquiry'),
    path('councillor_pannel_enroll_student/',views.councillor_pannel_enroll_student,name='councillor_pannel_enroll_student'),
    path('addmission_done/<int:id>/',views.addmission_done,name='addmission_done'),
    path('addmission_not_done/<int:id>/',views.addmission_not_done,name='addmission_not_done'),


    # TRAINER DASHBOARD ======================================
    path('trainersdashboard/',views.trainersDashboard, name="trainersdashboard"),
    path('classAdd/',views.addingClass, name="classAdd"),
    path('class/edit/', views.edit_class, name='edit_class'),
    path('class/delete/', views.delete_class, name='delete_class'),

]