from django.urls import path
from . import views import index

urlpatterns = [
    path('', views.index, name='index'),
    
]