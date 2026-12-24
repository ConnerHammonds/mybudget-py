from django.db import models
from django.contrib.auth.models import AbstractUser

# Django models create an autoincrementing id by default
# example: id = models.BigAutoField(primary_key=True)

# AbstractUser gives access to normal user fields plus whatever I add (phone number in this case)
class User(AbstractUser):
    phone_number = models.CharField(max_length=20, blank=True)
    item_id = models.CharField(max_length=255, blank=True, null=True)
    access_token = models.CharField(max_length=255, blank=True, null=True)

class Category(models.Model):
    budget = models.DecimalField(max_digits=12, decimal_places=2)
    amount_remaining = models.DecimalField(max_digits=12, decimal_places=2)
    #subtract purchases from budget. Reset monthly

class BankAccount(models.Model):

    ACCOUNT_TYPES = [('checking', 'Checking'), ('savings', 'Savings')]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    account_type = models.CharField(max_length=10, choices=ACCOUNT_TYPES)
    balance = models.DecimalField(max_digits=12, decimal_places=2)

class Transaction(models.Model):
    timestamp = models.DateTimeField() #think I will add the timestamp from the bank record
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.CharField(max_length=255, blank=True)
    account = models.ForeignKey(BankAccount, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
