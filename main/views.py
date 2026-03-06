from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from .models import UserProfile, Prediction
from django.contrib.auth.models import User

def home(request):
    return render(request, 'home.html')

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('user_dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def user_dashboard(request):
    profile = UserProfile.objects.get(user=request.user)
    predictions = Prediction.objects.filter(user=request.user)
    return render(request, 'user_dashboard.html', {'profile': profile})

# views.py

from django.shortcuts import render
from django.core.files.storage import default_storage
from django.conf import settings
from ultralytics import YOLO
import cv2
import time
from PIL import Image
import numpy as np
import os
from django.contrib import messages

# Load YOLOv9 model once
model_path = os.path.join(settings.BASE_DIR, "best.pt")
model = YOLO(model_path)


def predict_image_yolo(request):
    if request.method == 'POST' and request.FILES.get('image'):
        uploaded_file = request.FILES['image']
        image_name = uploaded_file.name.replace(" ", "_").replace(".", "_") + ".jpg"

        upload_path = os.path.join(settings.MEDIA_ROOT, 'uploads', 'predictions')
        os.makedirs(upload_path, exist_ok=True)

        full_input_path = os.path.join(upload_path, image_name)
        with open(full_input_path, 'wb+') as f:
            for chunk in uploaded_file.chunks():
                f.write(chunk)

        pil_image = Image.open(full_input_path).convert("RGB")

        t0 = time.time()
        results = model(pil_image)
        inference_time = round((time.time() - t0) * 1000, 1)

        # Plot prediction
        annotated_img = results[0].plot()  # numpy BGR
        annotated_img_rgb = cv2.cvtColor(annotated_img, cv2.COLOR_BGR2RGB)
        result_img_pil = Image.fromarray(annotated_img_rgb)

        result_filename = "result_" + image_name
        result_path = os.path.join(upload_path, result_filename)
        result_rel_path = os.path.join('uploads', 'predictions', result_filename)

        result_img_pil.save(result_path)

        return render(request, 'prediction.html', {
            'predicted_image_url': settings.MEDIA_URL + result_rel_path,
            'inference_time': f"{inference_time} ms",
            'num_objects': len(results[0].boxes)
        })

    return render(request, 'prediction.html')



import os
import nbformat
from nbconvert import HTMLExporter
from django.conf import settings
from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test

def staff_required(user):
    return user.is_staff

# @login_required
# @user_passes_test(staff_required)
def analysis_view(request):
    # point this at wherever you’ve placed your Notebook.ipynb
    nb_path = os.path.join(settings.BASE_DIR, 'DIOR.ipynb')

    # read the notebook
    with open(nb_path, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)

    # convert to HTML
    html_exporter = HTMLExporter()
    # you can choose 'classic', 'lab' or any other nbconvert template:
    html_exporter.template_name = 'classic'  
    body, _ = html_exporter.from_notebook_node(nb)

    # render into your template
    return render(request, 'analysis.html', {
        'notebook_html': body
    })

def analysis_view1(request):
    # point this at wherever you’ve placed your Notebook.ipynb
    nb_path = os.path.join(settings.BASE_DIR, 'VHR-10.ipynb')

    # read the notebook
    with open(nb_path, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)

    # convert to HTML
    html_exporter = HTMLExporter()
    # you can choose 'classic', 'lab' or any other nbconvert template:
    html_exporter.template_name = 'classic'  
    body, _ = html_exporter.from_notebook_node(nb)

    # render into your template
    return render(request, 'analysis1.html', {
        'notebook_html': body
    })


def admin_user_details(request):
    users = UserProfile.objects.all()
    return render(request, 'admin_user_details.html', {'users': users})


def admin_prediction_details(request):
    predictions = Prediction.objects.all()
    return render(request, 'admin_prediction_details.html', {'predictions': predictions})
def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user=(username=="admin" and password=="admin")
        if user:
            
            return render(request,'admin_home.html')  # or your custom dashboard
        messages.error(request, "Invalid credentials or not authorized.")

    return render(request, 'admin_login.html')