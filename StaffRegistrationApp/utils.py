from .models import UserModel

def get_logged_employee(request):
    employee_id = request.session.get('employee_id')

    if employee_id:
        return UserModel.objects.filter(id=employee_id).first()

    return None