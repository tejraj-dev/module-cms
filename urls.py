"""
URL configuration for cms module.
"""
from django.urls import path, include

app_name = 'cms'

urlpatterns = [
    # API endpoints
    path('api/', include('modules.cms.api.urls')),
]
