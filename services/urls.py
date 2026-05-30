
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path  # ✅ Correct import
from . import views  # ✅ Ensure views is imported


urlpatterns = [
    path('', views.index, name='home'),
    path('service_list/', views.list_service, name='list_services'),
    path('service_details/<int:id>/', views.detail_service, name='detail_services'),  # Added trailing slash for consistency

]



# ✅ Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
