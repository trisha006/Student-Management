from django.db import models
from django.conf import settings
from authentications.models import UserProfile 
# from custom_admin.models import Course

# Create your models here.
class Student(models.Model):
    user = models.OneToOneField(UserProfile,on_delete=models.CASCADE,
     blank=True,null=True,
    related_name='student_profile'
    )
    roll_no = models.CharField(max_length=6)
    course = models.ForeignKey("custom_admin.Course", on_delete=models.SET_NULL, blank=True, null=True )
    
    
    
    
    def __str__(self):
        return self.user.email if self.user else "No User"