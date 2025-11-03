from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    img = models.ImageField(upload_to='profile_images', default='blank-profile-pic.png')
    id = models.IntegerField(primary_key=True)

    def __str__(self):
        return self.name