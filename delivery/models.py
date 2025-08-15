from django.db import models

# Create your models here.
class Customer(models.Model):
  username = models.CharField(max_length = 20)
  email = models.CharField(max_length = 20)
  password = models.CharField(max_length = 20)
  
  def __str__(self):
    return f"{self.username} {self.email} {self.password}"
  

class Restaurant(models.Model):
  name = models.CharField(max_length=20)
  cuisine = models.CharField(max_length=200)
  picture = models.URLField(max_length=200, default="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSTBkR4TrQ2yBGV92K1tLf85d2o0-wWuxSAMg&s")
  rating = models.FloatField()
  
  def __str__(self):
    return f"{self.name} {self.cuisine} {self.rating}/5"
  
class MenuItem(models.Model):
  restaurant = models.ForeignKey(Restaurant, on_delete = models.CASCADE, related_name = "menu_items")
  
  name = models.CharField(max_length=20)
  image = models.URLField(max_length=200, default="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ2mDK5JDRLqzwfLgvhjwmU_AUtnsiLmi8JoQ&s")
  description = models.CharField(max_length=200)
  price = models.FloatField()
  is_veg = models.BooleanField(default=True)
  
  def __str__(self):
    return f"{self.name} {self.description} {self.price}"
  