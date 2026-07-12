from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LeaveForm
from .models import Leave


@login_required
def leave_list(request):
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    leave_type = request.GET.get('leave_type', '').strip()

    leaves = Leave.objects.select_related('employee').all()

    if query:
        leaves = leaves.filter(
            Q(employee__name__icontains=query) | Q(employee__employee_code__icontains=query)
        )

    if status:
        leaves = leaves.filter(status=status)

    if leave_type:
        leaves = leaves.filter(leave_type=leave_type)

    paginator = Paginator(leaves, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query,
        'status': status,
        'leave_type': leave_type,
        'status_choices': Leave.STATUS_CHOICES,
        'leave_type_choices': Leave.LEAVE_TYPE_CHOICES,
    }
    return render(request, 'leaves/leave_list.html', context)


@login_required
def leave_detail(request, pk):
    leave = get_object_or_404(Leave, pk=pk)
    return render(request, 'leaves/leave_detail.html', {'leave': leave})


@login_required
def leave_create(request):
    if request.method == 'POST':
        form = LeaveForm(request.POST)
        if form.is_valid():
            leave = form.save()
            messages.success(request, f"Leave application for '{leave.employee.name}' submitted.")
            return redirect('leave_list')
    else:
        form = LeaveForm()
    return render(request, 'leaves/leave_form.html', {'form': form, 'title': 'Apply Leave'})


@login_required
def leave_update(request, pk):
    leave = get_object_or_404(Leave, pk=pk)
    if request.method == 'POST':
        form = LeaveForm(request.POST, instance=leave)
        if form.is_valid():
            form.save()
            messages.success(request, "Leave application updated successfully.")
            return redirect('leave_list')
    else:
        form = LeaveForm(instance=leave)
    return render(request, 'leaves/leave_form.html', {'form': form, 'title': 'Edit Leave'})


@login_required
def leave_delete(request, pk):
    leave = get_object_or_404(Leave, pk=pk)
    if request.method == 'POST':
        leave.delete()
        messages.success(request, "Leave application deleted successfully.")
        return redirect('leave_list')
    return render(request, 'leaves/leave_confirm_delete.html', {'leave': leave})


@login_required
def dashboard(request):
    from employees.models import Employee

    context = {
        'total_employees': Employee.objects.count(),
        'total_leaves': Leave.objects.count(),
        'pending_leaves': Leave.objects.filter(status='PENDING').count(),
        'approved_leaves': Leave.objects.filter(status='APPROVED').count(),
        'rejected_leaves': Leave.objects.filter(status='REJECTED').count(),
        'recent_leaves': Leave.objects.select_related('employee').order_by('-applied_on')[:5],
    }
    return render(request, 'dashboard.html', context)
