"""
Profil API ViewSets
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from profil.models import ProgramStudi, Person, Dosen, Mahasiswa, Alumni, Mitra
from .serializers import (
    ProgramStudiSerializer, MitraSerializer, PersonSerializer,
    DosenSerializer, MahasiswaSerializer, AlumniSerializer
)


class ProgramStudiViewSet(viewsets.ModelViewSet):
    """ViewSet untuk Program Studi - Full CRUD"""
    queryset = ProgramStudi.objects.all()
    serializer_class = ProgramStudiSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status_peringkat']
    search_fields = ['nama_ps']
    ordering_fields = ['nama_ps', 'created_at']
    ordering = ['nama_ps']

    def get_permissions(self):
        """Only admin can create/update/delete"""
        if self.request.method in ['POST', 'PUT', 'DELETE', 'PATCH']:
            return [IsAdminUser()]
        return [IsAuthenticated()]


class MitraViewSet(viewsets.ModelViewSet):
    """ViewSet untuk Mitra - Full CRUD"""
    queryset = Mitra.objects.all()
    serializer_class = MitraSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['jenis_mitra', 'negara']
    search_fields = ['nama_mitra', 'contact_person', 'email']
    ordering_fields = ['nama_mitra', 'created_at']
    ordering = ['nama_mitra']

    def get_permissions(self):
        """Only admin can create/update/delete"""
        if self.request.method in ['POST', 'PUT', 'DELETE', 'PATCH']:
            return [IsAdminUser()]
        return [IsAuthenticated()]


class DosenViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet untuk Dosen - Read Only"""
    queryset = Dosen.objects.all()
    serializer_class = DosenSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['program_studi', 'kategori_dosen']
    search_fields = ['name', 'nidn', 'bidang_keahlian']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']

    @action(detail=True, methods=['get'])
    def dokumentasi(self, request, pk=None):
        """Get all dokumen terkait dengan dosen ini"""
        dosen = self.get_object()
        dokumen = dosen.get_documents()
        return Response({
            'dosen': DosenSerializer(dosen).data,
            'dokumen_count': dokumen.count(),
            'dokumen_ids': list(dokumen.values_list('id', flat=True))
        })


class MahasiswaViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet untuk Mahasiswa - Read Only"""
    queryset = Mahasiswa.objects.all()
    serializer_class = MahasiswaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['program_studi', 'status', 'angkatan']
    search_fields = ['name', 'nim']
    ordering_fields = ['name', 'angkatan', 'created_at']
    ordering = ['name']

    @action(detail=True, methods=['get'])
    def dokumentasi(self, request, pk=None):
        """Get all dokumen terkait dengan mahasiswa ini"""
        mahasiswa = self.get_object()
        dokumen = mahasiswa.get_documents()
        return Response({
            'mahasiswa': MahasiswaSerializer(mahasiswa).data,
            'dokumen_count': dokumen.count(),
            'dokumen_ids': list(dokumen.values_list('id', flat=True))
        })


class AlumniViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet untuk Alumni - Read Only"""
    queryset = Alumni.objects.all()
    serializer_class = AlumniSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['program_studi', 'angkatan']
    search_fields = ['name', 'nim']
    ordering_fields = ['name', 'tgl_lulus', 'created_at']
    ordering = ['-tgl_lulus']

    @action(detail=True, methods=['get'])
    def dokumentasi(self, request, pk=None):
        """Get all dokumen terkait dengan alumni ini"""
        alumni = self.get_object()
        dokumen = alumni.get_documents()
        return Response({
            'alumni': AlumniSerializer(alumni).data,
            'dokumen_count': dokumen.count(),
            'dokumen_ids': list(dokumen.values_list('id', flat=True))
        })
