from django.db import models

# Create your models here.

class Payment(models.Model):
    card_number = models.IntegerField(primary_key=True)
    exp_date = models.CharField( max_length=50)
    cvv = models.IntegerField()
    card_name = models.TextField() 
    price = models.DecimalField( max_digits=10, decimal_places=2)


    def __str__(self):
        return self.card_name
