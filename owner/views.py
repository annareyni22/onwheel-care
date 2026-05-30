from django.shortcuts import render, redirect
from django.contrib import messages
from .models import District, Admin  # Import required models
from .forms import AdminLoginForm  # Import the login form
from django.contrib.auth import logout
from django.contrib.auth.hashers import check_password
from django.contrib.sessions.backends.db import SessionStore
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from services.models import Services
from orders.models import  DeliveryAddress,Feedback
from .forms import ServiceForm
from django.shortcuts import render
from .forms import AddServiceForm
from orders.models import Order, orderd_product
from orders.models import Order, Schedule, orderd_product, DeliveryAddress
from customers.models import Customer


def district_list(request):
    districts = District.objects.all()  # Fetch all districts
    return render(request, 'district_list.html', {'districts': districts})

def admin_signout(request):
    request.session.flush()  # ✅ Clears the session completely
    request.session.modified = True  # ✅ Ensure changes take effect
    # messages.success(request, "You have been logged out.")
    return redirect("home")  # Redirect to admin login

def admin_login(request):
    if request.method == "POST":
        form = AdminLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            try:
                admin = Admin.objects.get(admin_name=username)
                
                # ✅ Check the password if stored in a hashed format
                if check_password(password, admin.admin_password):  
                    request.session["admin_name"] = admin.admin_name  # Store admin name in session
                    request.session["is_admin_logged_in"] = True  # Flag for admin session
                    request.session.set_expiry(360)  # ✅ Session expires after 1 hour (optional)
                    
                    # messages.success(request, "Login successful!")
                    return redirect("admin_index")  # Redirect to the admin dashboard
                else:
                    messages.error(request, "Invalid password.")
                    
            except Admin.DoesNotExist:
                messages.error(request, "Invalid username.")
    
    else:
        form = AdminLoginForm()

    return render(request, "login.html", {"form": form})

def admin_index(request):
    if not request.session.get("is_admin_logged_in"):
        messages.error(request, "You must be logged in to access this page.")
        return redirect("admin_login")  # Redirect to login if session doesn't exist

    return render(request, "admin_index.html")


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import District
from .forms import DistrictForm  # Make sure you have this form

def edit_district(request, district_id):
    district = get_object_or_404(District, id=district_id)

    if request.method == "POST":
        form = DistrictForm(request.POST, instance=district)
        if form.is_valid():
            form.save()
            messages.success(request, "District updated successfully!")
            return redirect("district_list")  # Redirect back to the list
    else:
        form = DistrictForm(instance=district)

    return render(request, "edit_district.html", {"form": form, "district": district})

def delete_district(request, district_id):
    district = get_object_or_404(District, id=district_id)
    district.delete()
    messages.success(request, "District deleted successfully!")
    return redirect("district_list")  # Redirect to the list after deletion

def add_district(request):
    if request.method == "POST":
        form = DistrictForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "New district added successfully!")
            return redirect("district_list")
    else:
        form = DistrictForm()

    return render(request, "add_district.html", {"form": form})

def all_services(request):
    services = Services.objects.all().order_by('-created_at')  # Fetch all records
    return render(request, 'all_services.html', {'services': services})

def edit_service(request, service_id):
    service = get_object_or_404(Services, id=service_id)  # Get the service or 404 if not found

    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES, instance=service)  # Bind form with data
        if form.is_valid():
            form.save()  # Save changes
            return redirect('all_services')  # Redirect to service list
    else:
        form = ServiceForm(instance=service)  # Pre-fill form with service data

    return render(request, 'edit_service.html', {'form': form, 'service': service})

def delete_service(request, service_id):
    service = get_object_or_404(Services, id=service_id)  # Get the service or return 404

    if request.method == 'POST':  # Confirm deletion
        service.delete()
        return redirect('all_services')  # Redirect to service list

    return render(request, 'delete_service.html', {'service': service}) 

def order_report(request):
    orders = Order.objects.all().order_by('-created_at')  # Fetch all orders, latest first
    return render(request, 'order_report.html', {'orders': orders})




def order_details(request):
    orders = Order.objects.select_related('owner__user').prefetch_related(
        'added_items', 
        'owner__user__deliveryaddress_set'  # Correct relation
    ).all()

    context = {"orders": orders}
    return render(request, "order_details.html", context)




from services.models import TypeService  # ✅ Ensure this is imported

def typeof_service(request):
    services = TypeService.objects.all()  # Fetch all services
    return render(request, 'typeof_service.html', {'services': services})

def manetypeservice_edit(request, service_id):
    service = get_object_or_404(TypeService, id=service_id)
    
    if request.method == "POST":
        service_name = request.POST.get("service_name", "").strip()
        
        if not service_name:
            messages.error(request, "Service name cannot be empty.")
        else:
            service.service_name = service_name
            service.save()
            messages.success(request, "Service updated successfully!")
            return redirect("types_of_services")
    
    return render(request, "edit_typeservice.html", {"service": service})

def add_service(request):
    if request.method == 'POST':
        form = AddServiceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('all_services')  # Adjust to your service list URL name
    else:
        form = AddServiceForm()
    return render(request, 'add_service.html', {'form': form})

def delete_typeservice(request, id):
    service = get_object_or_404(TypeService, id=id)
    service.delete()
    return redirect('types_of_services')  # replace with your actual list view name

def add_typeservice(request):
    if request.method == 'POST':
        service_name = request.POST.get('service_name').strip()
        if service_name:
            if not TypeService.objects.filter(service_name__iexact=service_name).exists():
                TypeService.objects.create(service_name=service_name)
                messages.success(request, "Service type added successfully!")
                return redirect('types_of_services')  # Adjust this to your listing page URL name
            else:
                messages.warning(request, "This service already exists.")
        else:
            messages.error(request, "Service name cannot be empty.")
    return render(request, 'add_typeservice.html')


def view_feedback(request):
    feedback_list = Feedback.objects.all().order_by('-id')  # latest first
    return render(request, 'view_feedback.html', {'feedback_list': feedback_list})



from django.shortcuts import render
from django.utils import timezone
from django.utils.dateparse import parse_date

def all_order_histories(request):
    current_date = timezone.now().date()  # We only care about the date part
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    # Start with upcoming orders
    orders = Order.objects.filter(date__gt=current_date)

    # Apply manual date filtering if both dates are provided
    if start_date and end_date:
        start = parse_date(start_date)
        end = parse_date(end_date)
        if start and end:
            orders = orders.filter(date__range=(start, end))

    # Order by earliest first
    orders = orders.order_by('date')

    # Prepare details and delivery address mappings
    order_details = {}
    delivery_addresses = {}

    for order in orders:
        ordered_products = orderd_product.objects.filter(order_id=order)
        order_details[order] = ordered_products

        delivery_address = DeliveryAddress.objects.filter(order_id=order.id).first()
        delivery_addresses[order.id] = delivery_address

    return render(request, 'all_orderhistories.html', {
        'orders': orders,
        'order_details': order_details,
        'delivery_addresses': delivery_addresses,
    })




from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404, redirect
from django.http import HttpResponseBadRequest
from django.core.mail import send_mail
from django.conf import settings




@csrf_exempt
def update_order_status(request, order_id):
    if request.method == 'POST':
        new_status = request.POST.get('new_status', '').lower()
        order = get_object_or_404(Order, id=order_id)
        if new_status in ['approved', 'completed']:
            order.status = new_status
            order.save()

            # ✅ If the new status is "approved", send an email to the delivery address
            if new_status == 'approved':
                delivery = DeliveryAddress.objects.filter(user=order.user).first()

                if delivery and delivery.email:
                    subject = f"Your Booking with Onwheel Care is Approved"
                    message = (
                        f"Hello {delivery.name},\n\n"
                        f"Your order has been approved and is now being processed.\n\n"
                        f"Order Details:\n"
                        f"Order ID: {order.id}\n"
                        f"Order Date: {order.date}\n"
                        f"Total Price: ₹{order.total_price}\n"
                        f"Status: {order.status.capitalize()}\n\n"
                        f"Thank you for choosing Onwheel Care!\n"
                        f"- Team Onwheel"
                    )
                    send_mail(
                        subject=subject,
                        message=message,
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[delivery.email],
                        fail_silently=False,
                    )
                    messages.success(request, "Order approved and email sent successfully.")

                else:
                    messages.warning(request, "Order approved, but delivery email not found.")

            return redirect('all_order_histories')
        else:
            return HttpResponseBadRequest("Invalid status value.")
    return HttpResponseBadRequest("Invalid request method.")



from django.shortcuts import render
from django.db.models import Count

def most_booked(request):
    # Most booked services
    most_common_services = (
        orderd_product.objects
        .values('service')
        .annotate(total=Count('service'))
        .order_by('-total')
    )

    # Most booked vehicle types
    most_common_vehicles = (
        orderd_product.objects
        .values('vehicle_type')
        .annotate(total=Count('vehicle_type'))
        .order_by('-total')
    )

    return render(request, 'most_booked.html', {
        'most_common_services': most_common_services,
        'most_common_vehicles': most_common_vehicles
    })
from django.shortcuts import render
from django.db.models import Sum
from django.utils.dateparse import parse_date

from django.db.models.functions import TruncDate


def sales_report(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    orders = []
    total_sales = 0
    daily_totals = []

    if start_date and end_date:
        orders = Order.objects.filter(date__date__range=[start_date, end_date])

        # Total sales
        total_sales = orders.aggregate(total=Sum('total_price'))['total'] or 0

        # Group by date and sum total_price
        daily_totals = (
            orders
            .annotate(day=TruncDate('date'))
            .values('day')
            .annotate(daily_total=Sum('total_price'))
            .order_by('day')
        )

    return render(request, 'money_report.html', {
        'orders': orders,
        'total_sales': total_sales,
        'start_date': start_date,
        'end_date': end_date,
        'daily_totals': daily_totals,
    })

from django.shortcuts import render

def customer_report(request):
    customers = Customer.objects.filter(delete_status=Customer.LIVE).order_by('-created_at')
    return render(request, 'customer_report.html', {'customers': customers})
