from django.urls import path
from .views import district_list,customer_report,sales_report,all_order_histories,most_booked,update_order_status, admin_login, admin_index, admin_signout,edit_district,delete_district,add_district,all_services,edit_service,order_report,delete_service,typeof_service,add_service,view_feedback
from . import views 




urlpatterns = [
    path("districts/", district_list, name="district_list"),  
    path("admin/login/", admin_login, name="admin_login"),
    path("admin-index", admin_index, name="admin_index"),  # Renamed for consistency
    path("admin/logout/", admin_signout, name="admin_logout"),  # Added trailing slash
    path("districts/add/", add_district, name="add_district"),
    path("districts/edit/<int:district_id>/", edit_district, name="edit_district"),  
    path("districts/delete/<int:district_id>/", delete_district, name="delete_district"),
    path('services/', all_services, name='all_services'),
    path('services/edit/<int:service_id>/', edit_service, name='edit_service'),
    path('services/delete/<int:service_id>/', delete_service, name='delete_service'),
    path('admin/orders/report/', order_report, name='order_report'),   path("admin/orders/details/", views.order_details, name="order_details"),
    path('types-of-services/', views.typeof_service, name='types_of_services'),
    path('add-service/', add_service, name='add_service'),
     path('type-service/delete/<int:id>/', views.delete_typeservice, name='delete_typeservice'),

    path('edit-service/<int:service_id>/', views.manetypeservice_edit, name='edit_typeservice'),
    path('add-typeservice/', views.add_typeservice, name='add_typeservice'),
    path('view-feedback/', view_feedback, name='view_feedback'),
    path('all-order-view/', all_order_histories, name='all_order_histories'),
    path('update-order-status/<int:order_id>/', update_order_status, name='update_order_status'),
    path('most-frequent-bookings/', most_booked, name='most_booked'),
    path('sales-report/', sales_report, name='sales_report'),
    path('customer-report/', customer_report, name='customer_report'),
]








