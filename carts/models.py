from django.db import models
from store.models import Product, Variation
from accounts.models import Account

# Create your models here.
# cart model
class Cart(models.Model):
    cart_id=models.CharField(max_length=250, blank=True)
    date_added=models.  DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.cart_id

# CartItem Model
class CartItem(models.Model):
    # add the user field to the CartItem model
    user=models.ForeignKey(Account, on_delete=models.CASCADE, null=True)
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    # store variation here
    variations=models.ManyToManyField(Variation, blank=True)
    cart=models.ForeignKey(Cart, on_delete=models.CASCADE, null=True)
    quantity=models.IntegerField()
    is_active=models.BooleanField(default=True)

    # sub_total function to calculate the total price of the product in the cart
    def sub_total(self):
        return self.product.price * self.quantity
    
    def __unicode__(self):
        return self.product