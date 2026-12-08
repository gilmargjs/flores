from django.conf.urls.static import static
from django.conf  import settings
from django.contrib import admin
from django.urls import path
from flower.views import  flores_view, new_flower_view
from accounts.views import register_view


urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', register_view, name='register'),
    path('flores/', flores_view, name='flores.html'),
    path('new_flower', new_flower_view, name='new_flower'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
