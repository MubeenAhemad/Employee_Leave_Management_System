from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, permissions

from .models import Leave
from .serializers import LeaveSerializer


class LeaveListCreateAPIView(generics.ListCreateAPIView):
    """
    GET  /api/leaves/  -> list all leave applications
         supports ?status=PENDING|APPROVED|REJECTED, ?leave_type=CASUAL|SICK|EARNED,
         ?search=<employee name or code>
    POST /api/leaves/  -> apply for leave
    """
    queryset = Leave.objects.select_related('employee').all()
    serializer_class = LeaveSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'leave_type', 'employee']
    search_fields = ['employee__name', 'employee__employee_code']
    ordering_fields = ['from_date', 'to_date', 'applied_on']


class LeaveRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/leaves/<id>/  -> retrieve one leave application
    PUT    /api/leaves/<id>/  -> full update (e.g. HR approving/rejecting)
    PATCH  /api/leaves/<id>/  -> partial update
    DELETE /api/leaves/<id>/  -> delete
    """
    queryset = Leave.objects.select_related('employee').all()
    serializer_class = LeaveSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
