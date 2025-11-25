from django.db import models
from django.contrib.auth.hashers import make_password, check_password

# Create your models here.

class Users(models.Model):
    email=models.EmailField()
    password=models.TextField()
    username=models.CharField(max_length=250,null=True)
    name=models.CharField(max_length=200,null=True)
    isactive=models.BooleanField(default=True)

    def __str__(self):
        return self.id
    
    def set_password(self, raw_password):
        self.password = make_password(raw_password)


    def check_password(self, raw_password):
        return check_password(raw_password, self.password)