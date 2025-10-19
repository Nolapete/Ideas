from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('scrape/', views.trigger_scrape, name='trigger_scrape'),
]