from .models import Cart, CartItem
from .views import cart_id


def counter(request):
    cart_count = 0
    if 'admin' in request.path:
        return {}
    else:
        try:
            cart=Cart.objects.filter(cart_id=cart_id(request)) # this cart_id contain session key
            # condition for checking if user is authenticated or not, if user is authenticated then we will get the cart items from Cart model and if user is not authenticated then we will get the cart items from CartItem model using the cart_id
            if request.user.is_authenticated:
                cart_items=CartItem.objects.all().filter(user=request.user)
            else:    
               cart_items=CartItem.objects.all().filter(cart=cart[:1])
               
            for cart_item in cart_items:
                cart_count += cart_item.quantity

        except Cart.DoesNotExist:
            cart_count = 0
    return dict(cart_count = cart_count)
