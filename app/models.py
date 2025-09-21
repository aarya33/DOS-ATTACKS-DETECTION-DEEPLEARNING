from django.db import models

# Create your models here.

class log(models.Model):
    login_id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    usertype=models.CharField(max_length=100)


class user(models.Model):
    user_id=models.AutoField(primary_key=True)
    login=models.ForeignKey(log,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    photo=models.CharField(max_length=100)
    phone=models.CharField(max_length=10)
    place=models.CharField(max_length=100)
    pin=models.CharField(max_length=6)
    gender=models.CharField(max_length=10)
    age=models.CharField(max_length=10)
    id_proof=models.CharField(max_length=200)
    email=models.CharField(max_length=100)


class branch(models.Model):
    branch_id=models.AutoField(primary_key=True)
    login=models.ForeignKey(log,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phone=models.CharField(max_length=10)
    ifsc_code=models.CharField(max_length=100) 
    email=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    pin=models.CharField(max_length=6)


class complaint(models.Model):
    complaint_id=models.AutoField(primary_key=True)
    sender_id=models.CharField(max_length=100)
    complaint=models.CharField(max_length=200)
    date=models.CharField(max_length=20)
    reply=models.CharField(max_length=200)


class feedback(models.Model):
    feedback_id=models.AutoField(primary_key=True)
    sender_id=models.CharField(max_length=100)
    feedback=models.CharField(max_length=200)

 
class report(models.Model):
    report_id=models.AutoField(primary_key=True)
    branch=models.ForeignKey(branch,on_delete=models.CASCADE)
    file=models.CharField(max_length=100)
    date=models.CharField(max_length=20)   


class account(models.Model):
    account_id=models.AutoField(primary_key=True)
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    account_no=models.CharField(max_length=100)
    ifsc_code=models.CharField(max_length=100)
    branch=models.ForeignKey(branch,on_delete=models.CASCADE)
    balance_amount=models.CharField(max_length=100)

    def __str__(self):
        return str(self.branch)


class iprequest(models.Model):
    iprequest_id=models.AutoField(primary_key=True)
    ipaddress=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    time=models.CharField(max_length=100)


class blocked(models.Model):
    blocked_id=models.AutoField(primary_key=True)
    ipaddress=models.CharField(max_length=100)




class transaction(models.Model):
    trans_id=models.AutoField(primary_key=True)
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    amount=models.CharField(max_length=100)
    type=models.CharField(max_length=100)
    date=models.CharField(max_length=20)

class Notifications(models.Model):
    notification_id=models.AutoField(primary_key=True)
    notification=models.CharField(max_length=100)
    date=models.CharField(max_length=20)
    