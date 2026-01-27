from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import RFIDTag, CustomUser
import json

def home(request):
    return render(request, "access_control/index.html")

@csrf_exempt
def validate_rfid(request):
    if request.method == "POST":
        data = json.loads(request.body)
        rfid_code = data.get("rfid")
        if not rfid_code:
            return JsonResponse({"error": "RFID is required"}, status=400)
        
        user = CustomUser.objects.filter(rfid_tag=rfid_code).first()
        if user:
            request.session['rfid_authenticated_user'] = user.username
            return JsonResponse({"valid": True, "message": "RFID validated. Proceed to password."})
        else:
            return JsonResponse({"valid": False, "message": "Invalid RFID."})

def admin_login(request):
    if request.method == "POST":
        username = request.session.get('rfid_authenticated_user')
        password = request.POST.get("password")
        if username:
            user = authenticate(request, username=username, password=password)
            if user and user.is_admin:
                login(request, user)
                return redirect("/admin-panel/")
            else:
                return render(request, "admin_login.html", {"error": "Invalid credentials"})
        else:
            return redirect("/rfid-login/")
    return render(request, "admin_login.html")

def user_login(request):
    if request.method == "POST":
        username = request.session.get('rfid_authenticated_user')
        password = request.POST.get("password")
        if username:
            user = authenticate(request, username=username, password=password)
            if user and not user.is_admin:
                login(request, user)
                return redirect("/user-dashboard/")
            else:
                return render(request, "user_login.html", {"error": "Invalid credentials"})
        else:
            return redirect("/rfid-login/")
    return render(request, "user_login.html")
