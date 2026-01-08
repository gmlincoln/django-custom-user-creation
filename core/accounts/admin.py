from django.contrib import admin
from .models import CustomUser

# Register your models here.

# admin.site.register(CustomUser)

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'role', 'username', 'first_name', 'last_name', 'email', 'is_staff', 'is_active')
    list_filter = ('role', 'email', 'is_staff', 'is_active')
    search_fields = ('email', 'username')
    ordering=('id',)