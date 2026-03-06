from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number  = models.CharField(max_length=20)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username

class Prediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    input_data = models.TextField()
    prediction_result = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction by {self.user.username} on {self.date}"
    
from django.db import models

class YoloPrediction(models.Model):
    image = models.ImageField(upload_to='uploads/')
    result_image = models.ImageField(upload_to='predictions/')
    num_objects = models.PositiveIntegerField()
    inference_time = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction on {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"
