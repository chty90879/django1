from django.http import HttpResponse
from .models import User

def index(request):
    return HttpResponse("H")


def User_list(request):
    users = User.objects.all()
    text = ""
    for user in users:
        text += f"{user.name} ({user.age} лет, {user.email})<br>"
    return HttpResponse(text)