from django.db import models
from django.contrib.auth.models import User

class Complaint(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=50, choices=[
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ], default='Pending')
    category = models.CharField(max_length=50, choices=[
        ('academic', 'Academic Issues'),
        ('facilities', 'Campus Facilities'),
        ('it', 'IT & Technical Support'),
        ('hostel', 'Hostel & Accommodation'),
        ('harassment', 'General Conduct'),
    ], default='academic')
    urgency = models.CharField(max_length=50, choices=[
        ('low', 'Low - General Feedback'),
        ('medium', 'Medium - Action Required'),
        ('high', 'High - Urgent Resolution'),
    ], default='low')
    attachment = models.FileField(upload_to='complaint_attachments/', null=True, blank=True)
    submitted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='complaints_submitted', null=True, blank=True)
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='complaints_assigned')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.status}"

class ComplaintUpdate(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name='updates')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Update for {self.complaint.title} by {self.author.username}"

    def __str__(self):
        return f"{self.title} - {self.status}"
