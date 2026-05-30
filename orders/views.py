from django.shortcuts import render,redirect

from django.contrib import messages
from services.models import Services
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Services, orderd_product
from django.urls import reverse
from django.contrib.auth.models import User
from django.db import models
from .models import DeliveryAddress
from .models import Vehicles,Cart
from decimal import Decimal
from .models import Cart, Order, User
from django.utils.timezone import now
from datetime import datetime
from django.utils.timezone import localtime, now
from datetime import datetime
from django.shortcuts import render
from .models import Schedule, Order

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Vehicles
from .models import Order,Schedule
from datetime import time  
from datetime import datetime







@login_required
def cart_view(request):
    current_username = request.user.username
    cart_items = Cart.objects.filter(username=current_username)

    total_adjusted_price = Decimal('0.0')

    for item in cart_items:
        service_price = Decimal(item.service_id.price)
        model_price = Decimal(item.model_name.model_price)
        adjusted_price = service_price * model_price
        item.adjusted_price = adjusted_price  # Assign adjusted price to the item
        total_adjusted_price += adjusted_price

    context = {
        'cart_items': cart_items,
        'total_adjusted_price': total_adjusted_price,
    }
    return render(request, 'cart.html', context)


@login_required 
def add_to_cart(request, service_id):
    if request.method == 'POST':
        user = request.user if request.user.is_authenticated else None
        car_type = request.POST.get('car_type')
        username = request.user
        service_id = request.POST.get('service_id')
        
        try:
            service = Services.objects.get(id=service_id)
            vehicle = Vehicles.objects.get(model_name=car_type)
        except (Services.DoesNotExist, Vehicles.DoesNotExist):
            messages.error(request, "Invalid service or vehicle.")
            return redirect('some_view_name')  # Replace with the appropriate view name

        # Create or update the cart entry
        cart_item, created = Cart.objects.get_or_create(
            username=username,
            service_id=service,
            model_name=vehicle,
        )

        if created:
            messages.success(request, "")
        else:
            messages.info(request, "")

        return redirect('cart')  # Replace with the name of your cart view
    else:
        messages.error(request, "Invalid request method.")
        return redirect('cart')  # Replace with the appropriate view name


@login_required
def remove_item_from_cart(request, pk):
    order = get_object_or_404(Cart, pk=pk)
    order.delete()
    return redirect('cart')
@login_required
def add_delivery_address(request):
    username = request.user
    
    if not username:
        messages.error(request, "Invalid user. Please try again.")
        return redirect("delivery_address")

    # Check if the user already has a delivery address
    address_instance = DeliveryAddress.objects.filter(user=username).first()
    cart_items = Cart.objects.filter(username=username)
    total_price = Decimal('0.0')

    # Calculate the total price from the cart items
    for item in cart_items:
        service_price = Decimal(item.service_id.price)
        model_price = Decimal(item.model_name.model_price)
        adjusted_price = service_price * model_price
        item.adjusted_price = adjusted_price  # Assign adjusted price to the item
        total_price += adjusted_price

    if request.method == "POST":
        scheduled_date_str = request.POST.get("scheduled_date")  
        scheduled_time_str = request.POST.get("scheduled_time")  

        form_data = {
            'username': username,
            'name': request.POST.get("name", "").strip(),
            'phone': request.POST.get("phone", "").strip(),
            'email': request.POST.get("email", "").strip(),
            'address': request.POST.get("address", "").strip(),
            'city': request.POST.get("city", "").strip(),
            'district': request.POST.get("district", "").strip(),
            'zip_code': request.POST.get("zip", "").strip(),
            'latitude': request.POST.get("latitude", "").strip(),
            'longitude': request.POST.get("longitude", "").strip(),
        }

        # Validate required fields
        if not all(form_data.values()):
            messages.error(request, "All fields are required.")
            return render(request, "delivery_address.html", {"form_data": form_data, "username": username, "address_instance": address_instance})

        if address_instance:
            # Update existing address instance
            address_instance.name = form_data['name']
            address_instance.phone = form_data['phone']
            address_instance.email = form_data['email']
            address_instance.address = form_data['address']
            address_instance.city = form_data['city']
            address_instance.district = form_data['district']
            address_instance.zip_code = form_data['zip_code']
            address_instance.latitude = form_data['latitude']
            address_instance.longitude = form_data['longitude']
            address_instance.save()
            messages.success(request, "Delivery address updated successfully!")
        else:
            # Create a new delivery address instance
            DeliveryAddress.objects.create(
                user=username,
                name=form_data['name'],
                phone=form_data['phone'],
                email=form_data['email'],
                address=form_data['address'],
                city=form_data['city'],
                district=form_data['district'],
                zip_code=form_data['zip_code'],
                latitude=form_data['latitude'],
                longitude=form_data['longitude']      
            )
            messages.success(request, "Delivery address added successfully!")

        # Calculate half of the total price
        half_total_price = total_price / Decimal('2')
        
        # Store the half price in the session
        request.session['amount'] = str(half_total_price)

        # Pass the half price and other details to the payment page
        return render(request, 'payment.html', {
            'amount': half_total_price,
            'scheduled_date_str': scheduled_date_str,
            'scheduled_time_str': scheduled_time_str
        })
    else:
        # If GET request, just render the page with total price and address information
        context = {
            "address_instance": address_instance,
            "username": username,
            "total_price": total_price,
        }
        return render(request, "delivery_address.html", context)







@login_required
def get_schedule(request):
    selected_date = request.POST.get("scheduled_date", None)
    schedules = Schedule.objects.all()  # Start with all schedules

    if selected_date:
        try:
            selected_date = datetime.strptime(selected_date, "%Y-%m-%d").date()  # Convert to date object
        except ValueError:
            selected_date = None

    if selected_date:
        # Get booked schedules for the selected date
        booked_schedules = Order.objects.filter(date__date=selected_date).values_list("scheduled_time_id", flat=True)
        schedules = schedules.exclude(id__in=booked_schedules)  # Exclude already booked slots

        # If selected date is today, filter out past time slots
        current_datetime = localtime(now())  # Get current time in local timezone (Kerala time)
        if selected_date == current_datetime.date():
            current_time = current_datetime.time()
            schedules = schedules.filter(start_time__gt=current_time)  # Show only future slots

    return render(request, "scehd.html", {"schedules": schedules})

from datetime import date
@login_required
def order_history(request):
    today = date.today()
    try:
        user = User.objects.get(username=request.user)

        upcoming_orders = Order.objects.filter(user=user, date__gte=today).order_by('date')
        past_orders = Order.objects.filter(user=user, date__lt=today).order_by('-date')

    except User.DoesNotExist:
        upcoming_orders = []
        past_orders = []

    return render(request, 'order_history.html', {
        'upcoming_orders': upcoming_orders,
        'past_orders': past_orders,
    })



@login_required
def bookingdetails(request):
    # Get the latest order
    latest_order = Order.objects.filter(user=request.user).order_by('-id').first()

    # Get products in that order
    carts = orderd_product.objects.filter(order_id=latest_order) if latest_order else []

    try:
        user = User.objects.get(username=request.user)
        order = Order.objects.filter(user=user, status="Processing").order_by('-id').first()
        addresses = DeliveryAddress.objects.filter(user=user)
        schedules = Schedule.objects.filter(order__user=user)

        # Send email if address and order exist
        if addresses.exists() and order:
            recipient_email = addresses.first().email

            # Render email content from a separate template
            email_body = render_to_string('booking_summary_email.html', {
                'carts': carts,
                'order': order,
                'addresses': addresses,
                'schedules': schedules,
                'request': request,
            })

            email = EmailMessage(
                subject='Your Booking Summary',
                body=email_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[recipient_email],
            )
            email.content_subtype = 'html'  # HTML email
            email.send()

    except User.DoesNotExist:
        order = None
        addresses = []
        schedules = []

    return render(request, 'bookingdetails.html', {
        'carts': carts,
        'order': order,
        'addresses': addresses,
        'schedules': schedules,
    })
from decimal import Decimal
from django.shortcuts import redirect
from django.contrib import messages
from .models import Cart, Order, orderd_product, Schedule
@login_required
def payment(request):
    if request.method == "POST":
        scheduled_date_str = request.POST.get("scheduled_date_str")  
        scheduled_time_str = request.POST.get("scheduled_time_str")  

        if not scheduled_date_str or not scheduled_time_str:
            messages.error(request, "Invalid schedule date or time.")
            return redirect('bookingdetails')

        try:
            scheduled_time = Schedule.objects.get(id=scheduled_time_str)
        except Schedule.DoesNotExist:
            messages.error(request, "Invalid scheduled time selected.")
            return redirect('bookingdetails')

        cart_items = Cart.objects.filter(username=request.user)
        if not cart_items.exists():
            messages.error(request, "Your cart is empty.")
            return redirect('bookingdetails')

        

        order = Order.objects.create(
            user=request.user,
            total_price=total_price,
            status="Processing",
            date=scheduled_date_str,
            scheduled_time=scheduled_time,
        )
@login_required
def payment(request):
    if request.method == "POST":
        scheduled_date_str = request.POST.get("scheduled_date_str")  
        scheduled_time_str = request.POST.get("scheduled_time_str")  

        if not scheduled_date_str or not scheduled_time_str:
            messages.error(request, "Invalid schedule date or time.")
            return redirect('bookingdetails')

        try:
            scheduled_time = Schedule.objects.get(id=scheduled_time_str)
        except Schedule.DoesNotExist:
            messages.error(request, "Invalid scheduled time selected.")
            return redirect('bookingdetails')

        cart_items = Cart.objects.filter(username=request.user)
        if not cart_items.exists():
            messages.error(request, "Your cart is empty.")
            return redirect('bookingdetails')

        total_price = sum(
        Decimal(item.service_id.price) * Decimal(item.model_name.model_price) 
        for item in cart_items
        )


        order = Order.objects.create(
            user=request.user,
            total_price=total_price,
            status="Processing",
            date=scheduled_date_str,
            scheduled_time=scheduled_time,
        )

        # Create ordered products
        order_products = [
            orderd_product(
                order_id=order,
                vehicle_type=item.model_name.model_name,
                service=item.service_id.title,
                item=item.service_id,
                price=Decimal(item.service_id.price) * Decimal(item.model_name.model_price)
            )
            for item in cart_items
        ]
        orderd_product.objects.bulk_create(order_products)

        # Update order_id in DeliveryAddress
        try:
            delivery_address = DeliveryAddress.objects.get(user=order.user)
            if delivery_address.order_id != order.id:
                delivery_address.order_id = order.id
                delivery_address.save(update_fields=["order_id"])
        except DeliveryAddress.DoesNotExist:
            pass  # No delivery address for this user

        cart_items.delete()  # Clear cart after order placement
        messages.success(request, "Your order has been placed successfully.")
        return redirect('bookingdetails')

    return redirect('home')




from .models import Feedback

def feedback_view(request):
    if request.method == "POST":
        description = request.POST.get("description")
        rating = request.POST.get("rating")

        if description and rating:
            Feedback.objects.create(
                username=request.user.username, 
                description=description,
                rating=rating
            )
            messages.success(request, "Feedback submitted successfully!")
            return redirect("home")
        else:
            messages.error(request, "Please provide both feedback and rating.")
            return redirect("feedback")

    return render(request, "feedback.html")  # Ensure you have a 'feedback.html' template


from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Order
def cancel_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == "POST" and order.status == "Processing":
        order.status = "Cancelled"
        order.date = None
        order.scheduled_time = None
        order.save()

    return redirect('order_history')

from django.shortcuts import render, redirect
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.contrib.auth.decorators import login_required
from django.conf import settings

from .models import Cart, Order  # Adjust model imports to match your app

@login_required
def send_booking_summary_email(request):
    carts = Cart.objects.filter(user=request.user)
    addresses = DeliveryAddress.objects.filter(user=request.user)
    order = Order.objects.filter(user=request.user).last()

    if not addresses.exists():
        # No address found, redirect back with error or message
        return render(request, 'booking_summary.html', {
            'carts': carts,
            'addresses': addresses,
            'order': order,
            'error': 'No address found to send email.'
        })

    recipient_email = addresses.first().email

    # Render the email body from a separate HTML template
    email_body = render_to_string('booking_summary_email.html', {
        'carts': carts,
        'addresses': addresses,
        'order': order,
        'request': request
    })

    email = EmailMessage(
        subject='Your Booking Summary',
        body=email_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[recipient_email],
    )
    email.content_subtype = 'html'  # This sends it as an HTML email
    email.send()

    return render(request, 'booking_summary.html', {
        'carts': carts,
        'addresses': addresses,
        'order': order,
        'success': f'Booking summary sent to {recipient_email}'
    })




