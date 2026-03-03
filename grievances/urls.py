from django.urls import path
from . import views

urlpatterns = [
    path('', views.LandingPageView.as_view(), name='landing'),
    path('submit/', views.SubmitComplaintView.as_view(), name='submit_complaint'),
    path('student/', views.StudentDashboardView.as_view(), name='student_dashboard'),
    path('staff/', views.StaffDashboardView.as_view(), name='staff_dashboard'),
]
