# context_processors.py

from StaffRegistrationApp.models import student_enquiry_model

def unread_enquiry_count(request):
    return {
        "unread_count": student_enquiry_model.objects.filter(
            is_recent=True
        ).count()
    }