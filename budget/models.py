from django.db import models


class User(models.Model):
    id
    name
    email
    password
    phone_number #optional
    bank_accounts #list of account_id's

    def __str__(self):
        return self.name

class category(models.Model):
    id
    budget #monthly budget
    amount_remaining #subtract purchases from budget. Reset monthly

class transaction(models.Model):
    id
    timestamp
    amount
    description
    account_id #fk
    category_id #fk

class account(models.Model):
    user_id #fk
    type #checking, savings
    balance
