from django.urls import path
from .views import show_catalog, show_phone

urlpatterns = [
    path('', show_catalog,name='catalog'),
    path('<slug:slug>/', show_phone, name='phone'),
]
