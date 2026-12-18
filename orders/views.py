from datetime import date

from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse

from carts.models import CartItem
from orders.models import Order, Payment
from .forms import OrderForm

import datetime
import json

from .models import Payment

# Create your views here.

# created payment view function to handle the payment processing logic. This function will be responsible for processing the payment details, saving them to the database, and returning an appropriate response to the user.
def payments(request):
    body = json.loads(request.body)
    order = Order.objects.get(
        user=request.user,
        is_ordered=False,
        order_number=body['orderID']
    )

    # Store transaction details inside Payment model
    payment = Payment(
        user=request.user,
        payment_id=body['transID'],
        payment_method=body['payment_method'],
        amount_paid=order.order_total,
        status=body['status'],
    )
    payment.save()

    order.payment = payment
    order.is_ordered = True
    order.save()

    # Send order number and transaction id back to sendData method via JsonResponse
    data = {
        'order_number': order.order_number,
        'transID': payment.payment_id,
    }
    return JsonResponse(data)

# create place_order view function to handle the order placement logic. This function will be responsible for processing the order details, saving them to the database, and returning an appropriate response to the user.
def place_order(request, total=0, quantity=0):
    current_user = request.user
   
    # if the cart count is less than or equal to 0, redirect to shop page with a message indicating that the cart is empty.
    cart_items = CartItem.objects.filter(user=current_user)
    cart_count = cart_items.count()
    if cart_count <= 0:
        return redirect('shop')  # Assuming 'shop' is the name of the shop page URL pattern

    # here, we calculate the total amount and quantity of items in the cart, as well as the tax and grand total for the order. This information will be used to create an order record in the database.
    grand_total = 0
    tax = 0
    for cart_item in cart_items:
        total += (cart_item.product.price * cart_item.quantity)
        quantity += cart_item.quantity
    tax = (2 * total) / 100
    grand_total = total + tax
    
    if request.method == 'POST':
        form = OrderForm(request.POST) 
        if form.is_valid():
            # store all the billing information in the order table and save the order details to the database.
            data = Order()
            data.user = current_user
            data.first_name = form.cleaned_data['first_name']
            data.last_name = form.cleaned_data['last_name']
            data.email = form.cleaned_data['email']
            data.phone = form.cleaned_data['phone']
            data.address_line_1 = form.cleaned_data['address_line_1']
            data.address_line_2 = form.cleaned_data['address_line_2']
            data.country = form.cleaned_data['country']
            data.state = form.cleaned_data['state']
            data.city = form.cleaned_data['city']
            data.pincode = form.cleaned_data['pincode']
            data.order_note = form.cleaned_data['order_note']
            data.order_total = grand_total
            data.tax = tax
            data.ip = request.META.get('REMOTE_ADDR') # give the ip address of the user who placed the order
            data.save() # save the order details to the database now it will generate an order id for the order which we can use to generate the order number.  
            
            # Generate Order Number
            yr = int(datetime.date.today().strftime('%Y')) # get the current year
            dt = int(datetime.date.today().strftime('%d')) # get the current date
            mt = int(datetime.date.today().strftime('%m')) # get the current month
            d = datetime.date(yr, mt, dt) # create a date object with the
            current_date = d.strftime("%Y%m%d") # format the date as a string in the format YYYYMMDD
            order_number = current_date + str(data.id) # concatenate the formatted date string with the order id to create a unique order number
            data.order_number = order_number # assign the generated order number to the order instance 
            data.save()

            # here, we retrieve the order instance from the database using the current user and the generated order number. We then create a context dictionary containing the order details, cart items, total amount, tax, and grand total. Finally, we redirect the user to the checkout page where they can review their order before proceeding with payment.
            order = Order.objects.get(user=current_user, is_ordered=False, order_number=order_number)
            context = {
                'order': order,
                'cart_items': cart_items,
                'total': total,
                'tax': tax,
                'grand_total': grand_total,
            }
            return render(request, 'orders/payments.html', context)

        else:
            return redirect('checkout')