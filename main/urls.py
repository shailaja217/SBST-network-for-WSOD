from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('analysis/', views.analysis_view, name='analysis'),
    path('analysis1/', views.analysis_view1, name='analysis1'),
    path('predict/', views.predict_image_yolo, name='predict_image_yolo'),
    path('admin_user_details/', views.admin_user_details, name='admin_user_details'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin/predictions/', views.admin_prediction_details, name='admin_prediction_details'),
]
