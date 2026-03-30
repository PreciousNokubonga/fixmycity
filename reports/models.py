from django.db import models

class Report(models.Model):
    CATEGORY_CHOICES = [
        ('water', 'Water Issue'),
        ('electricity', 'Electricity Fault'),
        ('pothole', 'Pothole'),
        ('sewage', 'Sewage Problem'),
        ('streetlight', 'Streetlight Issue'),
    ]

    STATUS_CHOICES = [
        ('received', 'Received'),
        ('assigned', 'Assigned'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=255)
    image = models.ImageField(upload_to='reports/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='received')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.location}"
    
    def get_category_display(self):
        return dict(self.CATEGORY_CHOICES).get(self.category, self.category)
    
    def get_status_display(self):
        return dict(self.STATUS_CHOICES).get(self.status, self.status)