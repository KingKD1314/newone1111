from django.shortcuts import render
from django.views.generic import TemplateView

class LandingPageView(TemplateView):
    template_name = 'grievances/landing.html'

class SubmitComplaintView(TemplateView):
    template_name = 'grievances/submit_complaint.html'

class StudentDashboardView(TemplateView):
    template_name = 'grievances/student_dashboard.html'

class StaffDashboardView(TemplateView):
    template_name = 'grievances/staff_dashboard.html'
