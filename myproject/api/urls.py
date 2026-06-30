"""
Main API URL configuration
"""
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    # API v1
    path('v1/', include('api.v1.urls')),

    # Token Authentication
    path('auth/token/', obtain_auth_token, name='api_token_auth'),

    # Swagger/OpenAPI Documentation
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
