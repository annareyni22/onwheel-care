
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path  # ✅ Correct import
from . import views  # ✅ Ensure views is imported

urlpatterns = [
    path('account',views.show_account, name='account'),
    path('logout',views.signout, name='logout'),

]


# ✅ Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
