from django.shortcuts import render
# from django.http import HttpResponse

# Create your views here.

def home(request):
    # return HttpResponse("Hello, Django!")
    return render(request,'index.html')

def login(request):
    return render(request,"login.html")

def logout(request):
    return render(request,"login.html")

# Profile Section

def userprofile(request):
    return render(request,'profile/userprofile.html')

def widgets(request):
    return render(request,'widgets.html')

def messages(request):
    return render(request,'chats/messages.html')

def conversations(request):
    return render(request,'chats/conversations.html')

def formwidget(request):
    return render(request,'forms/formwidget.html')