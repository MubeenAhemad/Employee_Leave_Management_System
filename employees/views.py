from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EmployeeForm
from .models import Employee


@login_required
def employee_list(request):
    query = request.GET.get('q', '').strip()
    department = request.GET.get('department', '').strip()

    employees = Employee.objects.all()

    if query:
        # Search by Employee Name and Employee ID (Module 4)
        employees = employees.filter(
            Q(name__icontains=query) | Q(employee_code__icontains=query)
        )

    if department:
        employees = employees.filter(department=department)

    paginator = Paginator(employees, 10)  # Bonus: pagination
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query,
        'department': department,
        'department_choices': Employee.DEPARTMENT_CHOICES,
    }
    return render(request, 'employees/employee_list.html', context)


@login_required
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    leaves = employee.leaves.all().order_by('-from_date')
    return render(request, 'employees/employee_detail.html', {'employee': employee, 'leaves': leaves})


@login_required
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            employee = form.save()
            messages.success(request, f"Employee '{employee.name}' added successfully.")
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employees/employee_form.html', {'form': form, 'title': 'Add Employee'})


@login_required
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, f"Employee '{employee.name}' updated successfully.")
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employees/employee_form.html', {'form': form, 'title': 'Update Employee'})


@login_required
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        name = employee.name
        employee.delete()
        messages.success(request, f"Employee '{name}' deleted successfully.")
        return redirect('employee_list')
    return render(request, 'employees/employee_confirm_delete.html', {'employee': employee})


@login_required
def employee_search_ajax(request):
    """Bonus: AJAX Search endpoint returning JSON results."""
    query = request.GET.get('q', '').strip()
    employees = Employee.objects.all()
    if query:
        employees = employees.filter(
            Q(name__icontains=query) | Q(employee_code__icontains=query)
        )[:10]
    else:
        employees = employees[:10]

    data = [
        {
            'id': e.id,
            'employee_code': e.employee_code,
            'name': e.name,
            'department': e.get_department_display(),
            'email': e.email,
        }
        for e in employees
    ]
    from django.http import JsonResponse
    return JsonResponse({'results': data})
