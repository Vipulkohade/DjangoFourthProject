from .utils import get_logged_employee

def logged_employee(request):
    return {
        'employee': get_logged_employee(request)
    }