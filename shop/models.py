from django.db import models
from django.contrib.auth.models import User
import uuid ,os

def get_filename(request, filename):
 unique_id = uuid.uuid4().hex
 return os.path.join("uplods",f"{unique_id}{filename}")

# Create your models here.
class Category(models.Model):
 name = models.CharField(max_length=255)
 description = models.TextField()
 image = models.ImageField(upload_to=get_filename)
 create_at = models.DateField(auto_now_add=True) 
 
class Product(models.Model):
  category=models.ForeignKey(Category, on_delete=models.CASCADE)
  name = models.CharField(max_length=255)
  product_image = models.ImageField(upload_to=get_filename)
  quantity = models.IntegerField()
  original_price = models.FloatField()
  sell_price =  models.FloatField()
  description = models.TextField()

  create_at = models.DateField(auto_now_add=True)
  
class Favourite(models.Model):
   user = models.ForeignKey(User,on_delete=models.CASCADE)
   product = models.ForeignKey(Product,on_delete=models.CASCADE)
   create_at = models.DateField(auto_now_add=True)

class Cart(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    product_qty = models.IntegerField()
    create_at = models.DateField(auto_now_add=True)

    @property
    def total_cost(self):
        return self.product_qty*self.product.sell_price   