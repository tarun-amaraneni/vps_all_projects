from django.db import models

from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    pan = models.CharField(max_length=10)
    aadhar = models.CharField(max_length=12)
    password = models.CharField(max_length=100)  # Store the generated password
    code = models.CharField(max_length=10, blank=True)
    activation_status = models.BooleanField(default=True)
    def __str__(self):
        return self.code
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def set_employer_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        instance.code = f'LBU{instance.id}'
        instance.save()

from django.db import models

class Company(models.Model):
    user_code = models.CharField(max_length=50)  # Reference to the user code
    company_name = models.CharField(max_length=255)
    address = models.TextField()
    phone_no = models.CharField(max_length=15)
    gst_no = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True)
    code = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return self.company_name


@receiver(post_save, sender=Company)
def set_employer_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        instance.code = f'LBC{instance.id}'
        instance.save()
from django.db import models

class Transactions(models.Model):
    date = models.DateField()
    from_person = models.CharField(max_length=255)  # 'from' is a reserved keyword in Python
    to_person = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    mode = models.CharField(max_length=50,)
    reason = models.TextField()
    category = models.CharField(max_length=50, blank=True, null=True)
    code = models.CharField(max_length=10, blank=True)
    user_code = models.CharField(max_length=100, blank=True)  # New column for user_code


    def __str__(self):
        return f"Transactions from {self.from_person} to {self.to_person} on {self.date}"
@receiver(post_save, sender=Transactions)
def set_employer_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        instance.code = f'RNO{instance.id}'
        instance.save()
from django.db import models