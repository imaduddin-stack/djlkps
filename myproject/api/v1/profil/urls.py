from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'profil'

router = DefaultRouter()
router.register(r'program-studi', views.ProgramStudiViewSet, basename='program-studi')
router.register(r'mitra', views.MitraViewSet, basename='mitra')
router.register(r'dosen', views.DosenViewSet, basename='dosen')
router.register(r'mahasiswa', views.MahasiswaViewSet, basename='mahasiswa')
router.register(r'alumni', views.AlumniViewSet, basename='alumni')

urlpatterns = [
    path('', include(router.urls)),
]
