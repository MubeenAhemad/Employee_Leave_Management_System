"""config URL Configuration"""
from django.contrib import admin
from django.contrib.auth.decorators import login_required
from django.urls import include, path
from django.views.generic import RedirectView

from employees.api_views import EmployeeListCreateAPIView, EmployeeRetrieveUpdateDestroyAPIView
from leaves.api_views import LeaveListCreateAPIView, LeaveRetrieveUpdateDestroyAPIView
from leaves.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),

    # Auth (bonus: Login & Logout)
    path('accounts/', include('accounts.urls')),

    # Web UI
    path('', RedirectView.as_view(pattern_name='dashboard', permanent=False)),
    path('dashboard/', dashboard, name='dashboard'),
    path('employees/', include('employees.urls')),
    path('leaves/', include('leaves.urls')),

    # REST APIs (Module 6)
    path('api/employees/', EmployeeListCreateAPIView.as_view(), name='api_employee_list'),
    path('api/employees/<int:pk>/', EmployeeRetrieveUpdateDestroyAPIView.as_view(), name='api_employee_detail'),
    path('api/leaves/', LeaveListCreateAPIView.as_view(), name='api_leave_list'),
    path('api/leaves/<int:pk>/', LeaveRetrieveUpdateDestroyAPIView.as_view(), name='api_leave_detail'),

    # DRF browsable API auth (bonus: API Authentication)
    path('api-auth/', include('rest_framework.urls')),
]
