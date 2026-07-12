from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('employee_code', 'name', 'email', 'department', 'mobile_number', 'date_of_joining')
    search_fields = ('employee_code', 'name', 'email')
    list_filter = ('department',)
