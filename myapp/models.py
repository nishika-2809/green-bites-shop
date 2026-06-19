from django.db import models

# Create your models here.
class Ecommercedb (models.Model):
    name=models.CharField (max_length=100,null=True,blank=True)
    email=models.CharField (max_length=100,null=True,blank=True)
    message=models.CharField (max_length=100,null=True,blank=True)
    message=models.CharField (max_length=100,null=True,blank=True)
class Productdb (models.Model):
    productname=models.CharField (max_length=100,null=True,blank=True)
    description=models.CharField (max_length=100,null=True,blank=True)
    price=models.IntegerField (max_length=100,null=True,blank=True)
    image=models.ImageField (upload_to="product",null=True,blank=True)

class userdb (models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    email=models.CharField(max_length=100,null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)
    confirm=models.CharField(max_length=100,null=True,blank=True)
    
class Cartdb (models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    pname=models.CharField(max_length=100,null=True,blank=True)
    quantity=models.IntegerField(null=True,blank=True)
    price=models.IntegerField(null=True,blank=True)
    tprice=models.IntegerField(null=True,blank=True)

class Checkoutdb(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    name=models.CharField(max_length=100,null=True,blank=True)
    address=models.CharField(max_length=100,null=True,blank=True)
    town=models.CharField(max_length=100,null=True,blank=True)
    postcode=models.IntegerField(null=True,blank=True)
    mobile=models.CharField(max_length=100,null=True,blank=True)
    email=models.CharField(max_length=100,null=True,blank=True)
    ordernotes=models.CharField(max_length=100,null=True,blank=True)
  


   

