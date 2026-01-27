from django.db import models
from django.utils import timezone

class RFIDScan(models.Model):
    tag_id = models.CharField(max_length=50)
    timestamp = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.tag_id