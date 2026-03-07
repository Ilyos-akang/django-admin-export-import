from django.db import models

class Phone(models.Model):
    title=models.CharField(max_length=200)
    info=models.TextField()
    price=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    brand=models.CharField(max_length=30)
    image=models.ImageField(upload_to='phones/',blank=True,null=True)
    memory=models.IntegerField(default=0)
    ram=models.IntegerField(default=0)
    is_activate=models.BooleanField(default=True)


    def __str__(self):
        return f"{self.title} | {self.brand}"