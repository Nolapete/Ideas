from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('genetics_scraper/', include('genetics_scraper.urls'), name='genetics_scraper'),
    path('planner/', include('planner.urls'), name='planner'),
]
