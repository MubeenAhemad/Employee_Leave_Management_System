import datetime
import random

from django.core.management.base import BaseCommand

from employees.models import Employee
from leaves.models import Leave


class Command(BaseCommand):
    help = "Seed the database with sample employees and leave applications for demo/testing."

    def handle(self, *args, **options):
        first_names = ["Aarav", "Isha", "Rohan", "Meera", "Kabir", "Ananya", "Vivaan", "Diya", "Arjun", "Sara"]
        last_names = ["Sharma", "Patel", "Iyer", "Reddy", "Nair", "Gupta", "Singh", "Verma", "Rao", "Kapoor"]
        departments = [d[0] for d in Employee.DEPARTMENT_CHOICES]

        created_employees = []
        for i in range(1, 16):
            code = f"EMP{i:03d}"
            employee, created = Employee.objects.get_or_create(
                employee_code=code,
                defaults={
                    "name": f"{random.choice(first_names)} {random.choice(last_names)}",
                    "email": f"employee{i}@kiranacademy.com",
                    "department": random.choice(departments),
                    "mobile_number": f"98765{i:05d}"[:10],
                    "date_of_joining": datetime.date(2022, 1, 1) + datetime.timedelta(days=i * 20),
                },
            )
            created_employees.append(employee)

        self.stdout.write(self.style.SUCCESS(f"{len(created_employees)} employees ready."))

        leave_types = [t[0] for t in Leave.LEAVE_TYPE_CHOICES]
        statuses = [s[0] for s in Leave.STATUS_CHOICES]
        count = 0
        for employee in created_employees:
            for _ in range(random.randint(1, 3)):
                start = datetime.date(2025, random.randint(1, 12), random.randint(1, 20))
                end = start + datetime.timedelta(days=random.randint(0, 4))
                Leave.objects.get_or_create(
                    employee=employee,
                    leave_type=random.choice(leave_types),
                    from_date=start,
                    to_date=end,
                    defaults={
                        "reason": "Personal reasons / medical / planned travel.",
                        "status": random.choice(statuses),
                    },
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f"~{count} leave applications created."))
