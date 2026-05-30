
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path  
from . import views 
from .views import bookingdetails,order_history,feedback_view,send_booking_summary_email


urlpatterns = [
    path('cart/', views.cart_view, name='cart'),
    path('orders/add_to_cart/<int:service_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove_item/<int:pk>/', views.remove_item_from_cart, name='remove_item'), 
    path('finalorders/', bookingdetails, name='bookingdetails'),
    path('historyorders/', order_history, name='order_history'),
    path('checkout-add-delivery/', views.add_delivery_address, name='delivery_address'),
    path('get_schedule/', views.get_schedule, name='get_schedule'),
    path('payment/', views.payment, name='payment'),
    path('feedback/', feedback_view, name='feedback'),
    path('cancel_order/<int:order_id>/', views.cancel_order, name='cancel_order'),
    path('send-booking-email/', views.send_booking_summary_email, name='send_booking_email'),





     # ✅ Added trailing slash
]

# ✅ Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
