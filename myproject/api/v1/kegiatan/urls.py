from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'kegiatan'

router = DefaultRouter()
router.register(r'penelitian-dosen', views.PenelitianDosenViewSet, basename='penelitian-dosen')
router.register(r'pengabdian-dosen', views.PengabdianDosenViewSet, basename='pengabdian-dosen')
router.register(r'kerjasama', views.KerjasamaViewSet, basename='kerjasama')

urlpatterns = [
    path('', include(router.urls)),
]
