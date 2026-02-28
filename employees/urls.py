from django.urls import path
from .views import (
    EmployeeListCreateView,
    EmployeeDeleteView,
    AttendanceCreateView,
    AttendanceListView,
    dashboard_summary
)

urlpatterns = [
    path("employees/", EmployeeListCreateView.as_view()),
    path("employees/<int:id>/", EmployeeDeleteView.as_view()),
    path("dashboard-summary/", dashboard_summary),

    path("attendance/", AttendanceCreateView.as_view()),
    path("attendance/list/", AttendanceListView.as_view()),
]