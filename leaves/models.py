from django.core.exceptions import ValidationError
from django.db import models

from employees.models import Employee


class Leave(models.Model):
    LEAVE_TYPE_CHOICES = [
        ('CASUAL', 'Casual'),
        ('SICK', 'Sick'),
        ('EARNED', 'Earned'),
    ]

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]

    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE, related_name='leaves'
    )
    leave_type = models.CharField(max_length=10, choices=LEAVE_TYPE_CHOICES)
    from_date = models.DateField()
    to_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')

    applied_on = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-applied_on']

    def clean(self):
        # Validation: From Date must not be greater than To Date
        if self.from_date and self.to_date and self.from_date > self.to_date:
            raise ValidationError("From Date must not be greater than To Date.")

    def save(self, *args, **kwargs):
        self.full_clean(exclude=None)
        super().save(*args, **kwargs)

    @property
    def number_of_days(self):
        return (self.to_date - self.from_date).days + 1

    def __str__(self):
        return f"{self.employee.name} - {self.get_leave_type_display()} ({self.from_date} to {self.to_date})"
