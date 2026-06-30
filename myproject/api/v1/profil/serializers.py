"""
Profil API Serializers
"""
from rest_framework import serializers
from profil.models import ProgramStudi, Person, Dosen, Mahasiswa, Alumni, Mitra


class ProgramStudiSerializer(serializers.ModelSerializer):
    """Serializer untuk Program Studi"""
    class Meta:
        model = ProgramStudi
        fields = [
            'id', 'nama_ps', 'status_peringkat', 'sk_number',
            'sk_date', 'expiry_date', 'description', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class MitraSerializer(serializers.ModelSerializer):
    """Serializer untuk Mitra"""
    class Meta:
        model = Mitra
        fields = [
            'id', 'nama_mitra', 'jenis_mitra', 'alamat', 'kota', 'provinsi',
            'negara', 'contact_person', 'email', 'phone', 'website',
            'deskripsi', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class PersonSerializer(serializers.ModelSerializer):
    """Serializer untuk Person (umum)"""
    program_studi_detail = ProgramStudiSerializer(source='program_studi', read_only=True)

    class Meta:
        model = Person
        fields = [
            'id', 'person_type', 'name', 'program_studi', 'program_studi_detail',
            'nidn', 'nidk', 'kategori_dosen', 'academic_position',
            'research_interests', 'bidang_keahlian',
            'nim', 'status', 'jenis_pendaftaran', 'angkatan',
            'tgl_masuk', 'tgl_lulus', 'ipk', 'total_credits_completed',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class DosenSerializer(serializers.ModelSerializer):
    """Serializer untuk Dosen (proxy dari Person)"""
    program_studi_detail = ProgramStudiSerializer(source='program_studi', read_only=True)

    class Meta:
        model = Dosen
        fields = [
            'id', 'name', 'program_studi', 'program_studi_detail',
            'nidn', 'nidk', 'kategori_dosen', 'academic_position',
            'research_interests', 'bidang_keahlian', 'perusahaan_industri',
            'sertifikasi_insinyur', 'nomor_sertifikasi_insinyur',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'person_type', 'created_at', 'updated_at']


class MahasiswaSerializer(serializers.ModelSerializer):
    """Serializer untuk Mahasiswa (proxy dari Person)"""
    program_studi_detail = ProgramStudiSerializer(source='program_studi', read_only=True)

    class Meta:
        model = Mahasiswa
        fields = [
            'id', 'name', 'nim', 'program_studi', 'program_studi_detail',
            'status', 'jenis_pendaftaran', 'angkatan',
            'tgl_masuk', 'tgl_lulus', 'ipk', 'total_credits_completed',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'person_type', 'created_at', 'updated_at']


class AlumniSerializer(serializers.ModelSerializer):
    """Serializer untuk Alumni (proxy dari Person)"""
    program_studi_detail = ProgramStudiSerializer(source='program_studi', read_only=True)

    class Meta:
        model = Alumni
        fields = [
            'id', 'name', 'nim', 'program_studi', 'program_studi_detail',
            'jenis_pendaftaran', 'angkatan', 'tgl_masuk', 'tgl_lulus', 'ipk',
            'total_credits_completed', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'person_type', 'status', 'created_at', 'updated_at']
