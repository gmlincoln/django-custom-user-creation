from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class CustomUser(AbstractUser):
    CHOICE_ROLES = (
        ('recruiter', 'Recruiter'),
        ('job_seeker', 'Job Seeker')
    )
    
    role = models.CharField(max_length=100, choices=CHOICE_ROLES)
    profile_img = models.ImageField(upload_to='profiles/', null=True, blank=True)