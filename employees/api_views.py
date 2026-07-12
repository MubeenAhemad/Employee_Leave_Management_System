from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, permissions

from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeListCreateAPIView(generics.ListCreateAPIView):
    """
    GET  /api/employees/  -> list all employees (supports ?search= and ?department=)
    POST /api/employees/  -> create a new employee
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['department']
    search_fields = ['name', 'employee_code', 'email']
    ordering_fields = ['name', 'date_of_joining', 'employee_code']


class EmployeeRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/employees/<id>/  -> retrieve one employee
    PUT    /api/employees/<id>/  -> full update
    PATCH  /api/employees/<id>/  -> partial update
    DELETE /api/employees/<id>/  -> delete
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
