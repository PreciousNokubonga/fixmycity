from django.db import models

class ServiceAlert(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    area = models.CharField(max_length=200)
    date = models.DateTimeField()
    
    def __str__(self):
        return self.title
