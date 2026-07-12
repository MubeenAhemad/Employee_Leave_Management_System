from django.core.validators import RegexValidator
from django.db import models


mobile_validator = RegexValidator(
    regex=r'^\+?\d{10,15}$',
    message="Mobile number must contain 10 to 15 digits, optionally starting with '+'."
)


class Employee(models.Model):
    DEPARTMENT_CHOICES = [
        ('HR', 'Human Resources'),
        ('ENG', 'Engineering'),
        ('SALES', 'Sales'),
        ('MKT', 'Marketing'),
        ('FIN', 'Finance'),
        ('OPS', 'Operations'),
        ('SUPPORT', 'Customer Support'),
    ]

    employee_code = models.CharField(
        max_length=20, unique=True, verbose_name="Employee ID",
        help_text="Unique employee identifier, e.g. EMP001"
    )
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=20, choices=DEPARTMENT_CHOICES)
    mobile_number = models.CharField(max_length=15, validators=[mobile_validator])
    date_of_joining = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.employee_code} - {self.name}"
