from django.db import models

class contact(models.Model):
    name=models.CharField(max_length=255)
    email=models.EmailField()
    subject = models.CharField(max_length=255, blank=True, default='')
    massage=models.TextField()
    created_date=models.DateTimeField(auto_now_add=True)
    updated_date=models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ['created_date']
        
    def __str__(self):
        return f'{self.subject or "No subject"} - send by {self.name}'

class Newsletter(models.Model):
        email=models.EmailField()

        def __str__(self):
             return self.email