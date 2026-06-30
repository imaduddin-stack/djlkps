"""
Kegiatan API ViewSets
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from kegiatan.models import PenelitianDosen, PengabdianDosen, Kerjasama
from dokumen.models import Dokumen
from .serializers import (
    PenelitianDosenSerializer, PengabdianDosenSerializer, KerjasamaSerializer
)


class PenelitianDosenViewSet(viewsets.ModelViewSet):
    """ViewSet untuk Penelitian Dosen - Full CRUD"""
    queryset = PenelitianDosen.objects.all()
    serializer_class = PenelitianDosenSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['sumber_dana', 'kesesuian_kompetensi_inti_ps']
    search_fields = ['judul', 'bidang_ilmu', 'mitra__nama_mitra']
    ordering_fields = ['tanggal_mulai', 'dana_total', 'created_at']
    ordering = ['-tanggal_mulai']

    @action(detail=True, methods=['post'])
    def attach_dokumen(self, request, pk=None):
        """Attach dokumen ke penelitian"""
        kegiatan = self.get_object()
        dokumen_id = request.data.get('dokumen_id')
        deskripsi_link = request.data.get('deskripsi_link', '')

        try:
            dokumen = Dokumen.objects.get(id=dokumen_id)
            kegiatan.attach_document(dokumen, deskripsi_link)
            return Response({'status': 'Dokumen berhasil ditambahkan'})
        except Dokumen.DoesNotExist:
            return Response(
                {'error': 'Dokumen tidak ditemukan'},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=True, methods=['post'])
    def detach_dokumen(self, request, pk=None):
        """Detach dokumen dari penelitian"""
        kegiatan = self.get_object()
        dokumen_id = request.data.get('dokumen_id')

        try:
            dokumen = Dokumen.objects.get(id=dokumen_id)
            kegiatan.detach_document(dokumen)
            return Response({'status': 'Dokumen berhasil dihapus'})
        except Dokumen.DoesNotExist:
            return Response(
                {'error': 'Dokumen tidak ditemukan'},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=True, methods=['get'])
    def dokumentasi(self, request, pk=None):
        """Get all dokumen terkait penelitian"""
        kegiatan = self.get_object()
        dokumen = kegiatan.get_documents()
        return Response({
            'kegiatan': PenelitianDosenSerializer(kegiatan).data,
            'dokumen_count': dokumen.count(),
            'dokumen_ids': list(dokumen.values_list('id', flat=True))
        })


class PengabdianDosenViewSet(viewsets.ModelViewSet):
    """ViewSet untuk Pengabdian Dosen - Full CRUD"""
    queryset = PengabdianDosen.objects.all()
    serializer_class = PengabdianDosenSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['sumber_dana', 'kesesuian_kompetensi_inti_ps']
    search_fields = ['judul', 'bidang_ilmu', 'mitra__nama_mitra']
    ordering_fields = ['tanggal_mulai', 'dana_total', 'created_at']
    ordering = ['-tanggal_mulai']

    @action(detail=True, methods=['post'])
    def attach_dokumen(self, request, pk=None):
        """Attach dokumen ke pengabdian"""
        kegiatan = self.get_object()
        dokumen_id = request.data.get('dokumen_id')
        deskripsi_link = request.data.get('deskripsi_link', '')

        try:
            dokumen = Dokumen.objects.get(id=dokumen_id)
            kegiatan.attach_document(dokumen, deskripsi_link)
            return Response({'status': 'Dokumen berhasil ditambahkan'})
        except Dokumen.DoesNotExist:
            return Response(
                {'error': 'Dokumen tidak ditemukan'},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=True, methods=['post'])
    def detach_dokumen(self, request, pk=None):
        """Detach dokumen dari pengabdian"""
        kegiatan = self.get_object()
        dokumen_id = request.data.get('dokumen_id')

        try:
            dokumen = Dokumen.objects.get(id=dokumen_id)
            kegiatan.detach_document(dokumen)
            return Response({'status': 'Dokumen berhasil dihapus'})
        except Dokumen.DoesNotExist:
            return Response(
                {'error': 'Dokumen tidak ditemukan'},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=True, methods=['get'])
    def dokumentasi(self, request, pk=None):
        """Get all dokumen terkait pengabdian"""
        kegiatan = self.get_object()
        dokumen = kegiatan.get_documents()
        return Response({
            'kegiatan': PengabdianDosenSerializer(kegiatan).data,
            'dokumen_count': dokumen.count(),
            'dokumen_ids': list(dokumen.values_list('id', flat=True))
        })


class KerjasamaViewSet(viewsets.ModelViewSet):
    """ViewSet untuk Kerjasama - Full CRUD"""
    queryset = Kerjasama.objects.all()
    serializer_class = KerjasamaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['nama_mitra', 'judul_kegiatan']
    ordering_fields = ['nama_mitra', 'created_at']
    ordering = ['nama_mitra']

    @action(detail=True, methods=['post'])
    def attach_dokumen(self, request, pk=None):
        """Attach dokumen ke kerjasama"""
        kerjasama = self.get_object()
        dokumen_id = request.data.get('dokumen_id')
        deskripsi_link = request.data.get('deskripsi_link', '')

        try:
            dokumen = Dokumen.objects.get(id=dokumen_id)
            kerjasama.attach_document(dokumen, deskripsi_link)
            return Response({'status': 'Dokumen berhasil ditambahkan'})
        except Dokumen.DoesNotExist:
            return Response(
                {'error': 'Dokumen tidak ditemukan'},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=True, methods=['get'])
    def dokumentasi(self, request, pk=None):
        """Get all dokumen terkait kerjasama"""
        kerjasama = self.get_object()
        dokumen = kerjasama.get_documents()
        return Response({
            'kerjasama': KerjasamaSerializer(kerjasama).data,
            'dokumen_count': dokumen.count(),
            'dokumen_ids': list(dokumen.values_list('id', flat=True))
        })
