from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    department_display = serializers.CharField(source='get_department_display', read_only=True)

    class Meta:
        model = Employee
        fields = [
            'id', 'employee_code', 'name', 'email', 'department', 'department_display',
            'mobile_number', 'date_of_joining', 'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
