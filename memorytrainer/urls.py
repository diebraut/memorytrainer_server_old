from django.contrib import admin
from django.urls import path
from . import views
from .views import get_package_details

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),  # Startseite
    path('index/', views.index, name='index_redirect'),  # Zusätzliche URL /index
    path('get_subcategories/<int:category_id>/', views.get_subcategories, name='get_subcategories'),
    path('package/<int:package_id>/', get_package_details, name='get_package_details'),
    path('get_details/<int:category_id>/<int:subcategory_id>/', views.get_details, name='get_details'),
]