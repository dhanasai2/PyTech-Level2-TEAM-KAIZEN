from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_number', 'first_name', 'last_name', 'email',
                    'department', 'year_of_study', 'gender']
    list_filter = ['department', 'year_of_study', 'gender']
    search_fields = ['first_name', 'last_name', 'roll_number', 'email']
    ordering = ['roll_number']
