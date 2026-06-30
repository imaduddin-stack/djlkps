"""
API v1 URL configuration
"""
from django.urls import path, include

app_name = 'v1'

urlpatterns = [
    path('profil/', include('api.v1.profil.urls')),
    path('kegiatan/', include('api.v1.kegiatan.urls')),
    path('luaran/', include('api.v1.luaran.urls')),
    path('sarpras/', include('api.v1.sarpras.urls')),
    path('spmi/', include('api.v1.spmi.urls')),
    path('dokumen/', include('api.v1.dokumen.urls')),
    path('auth/', include('api.v1.auth.urls')),
]
