from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Employee, Attendance
from .serializers import EmployeeSerializer, AttendanceSerializer
from rest_framework.decorators import api_view
from django.utils.timezone import now


class EmployeeListCreateView(generics.ListCreateAPIView):
    queryset = Employee.objects.all().order_by('-created_at')
    serializer_class = EmployeeSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(
            {"errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )
        
class EmployeeDeleteView(generics.DestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field = "id"
    

class AttendanceCreateView(generics.CreateAPIView):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(
            {"errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )
        
class AttendanceListView(APIView):

    def get(self, request):
        employee_id = request.query_params.get("employee_id")

        if not employee_id:
            return Response(
                {"error": "employee_id query parameter is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            employee = Employee.objects.get(employee_id=employee_id)
        except Employee.DoesNotExist:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        attendance = Attendance.objects.filter(employee=employee).order_by('-date')
        serializer = AttendanceSerializer(attendance, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
@api_view(["GET"])
def dashboard_summary(request):
    today = now().date()

    total_employees = Employee.objects.count()
    present_today = Attendance.objects.filter(date=today, status="Present").count()
    absent_today = Attendance.objects.filter(date=today, status="Absent").count()

    return Response({
        "total_employees": total_employees,
        "present_today": present_today,
        "absent_today": absent_today
    })