from django.contrib import admin
from .models import Profile, Admins

# Register your models here.
admin.site.register(Profile)
admin.site.register(Admins)