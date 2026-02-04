from django.urls import path, include
from landing_app import urls as landing_urls

urlpatterns = [
    path('', include(landing_urls)),
]

