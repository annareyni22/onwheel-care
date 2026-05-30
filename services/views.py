from django.shortcuts import render
from . models import Services,TypeService
from django.core.paginator import Paginator
from orders.models import Vehicles


def index(request):
    featured_services = Services.objects.order_by('priority')[:4]
    latest_services = Services.objects.order_by('-id')[:4]
    context = {
        'featured_services': featured_services,
        'latest_services': latest_services
    }
    return render(request, 'index.html', context)





def list_service(request):
    """
    Returns the service list page filtered by service type and paginated.
    """
    # Get query params
    page = request.GET.get('page', 1)
    selected_type = request.GET.get('type', '')

    # Fetch all service types for dropdown
    all_types = TypeService.objects.all()

    # Base queryset
    services_list = Services.objects.all()

    # Filter services by selected type
    if selected_type:
        services_list = services_list.filter(service_type__service_name=selected_type)

    # Default sorting
    services_list = services_list.order_by('priority')

    # Paginate
    paginator = Paginator(services_list, 4)
    services_page = paginator.get_page(page)

    context = {
        'services': services_page,
        'selected_type': selected_type,
        'all_types': all_types,
    }
    return render(request, 'services.html', context)



    
def detail_service(request, id):
    vehicles = Vehicles.objects.all()  # Fetch all vehicles from the Vehicles model
    service = Services.objects.get(id=id)  # Fetch the specific service based on the ID
    
    form_data = request.GET  # Assuming you use GET method or retrieve form data
    
    # Get the username of the currently logged-in user (if logged in)
    username = request.user.username if request.user.is_authenticated else None
    
    context = {
        'vehicles': vehicles,
        'form_data': form_data,
        'service': service,
        'username': username,  # Add the username to the context
    }
    
    return render(request, 'service_details.html', context)





