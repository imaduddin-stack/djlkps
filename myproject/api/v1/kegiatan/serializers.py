"""
Kegiatan API Serializers
"""
from rest_framework import serializers
from kegiatan.models import PenelitianDosen, PengabdianDosen, Kerjasama
from api.v1.profil.serializers import DosenSerializer, MitraSerializer


class PenelitianDosenSerializer(serializers.ModelSerializer):
    """Serializer untuk Penelitian Dosen"""
    mitra_detail = MitraSerializer(source='mitra', read_only=True)
    dosen_names = serializers.SerializerMethodField()

    class Meta:
        model = PenelitianDosen
        fields = [
            'id', 'judul', 'jenis', 'tanggal_mulai', 'tanggal_selesai',
            'deskripsi', 'mitra', 'mitra_detail', 'sumber_dana', 'dana_total',
            'bidang_ilmu', 'kesesuian_kompetensi_inti_ps', 'dosen', 'dosen_names',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'jenis', 'created_at', 'updated_at']

    def get_dosen_names(self, obj):
        return [d.name for d in obj.dosen.all()]


class PengabdianDosenSerializer(serializers.ModelSerializer):
    """Serializer untuk Pengabdian Dosen"""
    mitra_detail = MitraSerializer(source='mitra', read_only=True)
    dosen_names = serializers.SerializerMethodField()

    class Meta:
        model = PengabdianDosen
        fields = [
            'id', 'judul', 'jenis', 'tanggal_mulai', 'tanggal_selesai',
            'deskripsi', 'mitra', 'mitra_detail', 'sumber_dana', 'dana_total',
            'bidang_ilmu', 'kesesuian_kompetensi_inti_ps', 'dosen', 'dosen_names',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'jenis', 'created_at', 'updated_at']

    def get_dosen_names(self, obj):
        return [d.name for d in obj.dosen.all()]


class KerjasamaSerializer(serializers.ModelSerializer):
    """Serializer untuk Kerjasama"""
    class Meta:
        model = Kerjasama
        fields = [
            'id', 'nama_mitra', 'judul_kegiatan',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
