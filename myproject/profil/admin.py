from django.contrib import admin
from .models import ProgramStudi, Person, Dosen, Mahasiswa, Alumni, Mitra


@admin.register(ProgramStudi)
class ProgramStudiAdmin(admin.ModelAdmin):
    list_display = ['nama_ps', 'status_peringkat', 'sk_number', 'sk_date']
    list_filter = ['status_peringkat', 'created_at']
    search_fields = ['nama_ps']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Program Studi', {
            'fields': ('nama_ps', 'status_peringkat', 'description')
        }),
        ('Dokumen SK', {
            'fields': ('sk_number', 'sk_date', 'expiry_date')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ['name', 'person_type', 'program_studi', 'status']
    list_filter = ['person_type', 'status', 'program_studi']
    search_fields = ['name', 'nidn', 'nim']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Dosen)
class DosenAdmin(admin.ModelAdmin):
    list_display = ['name', 'kategori_dosen', 'academic_position', 'program_studi']
    list_filter = ['kategori_dosen', 'program_studi']
    search_fields = ['name', 'nidn']
    readonly_fields = ['created_at', 'updated_at', 'person_type']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': ('name', 'program_studi', 'person_type')
        }),
        ('Identifikasi Dosen', {
            'fields': ('nidn', 'nidk', 'kategori_dosen')
        }),
        ('Posisi & Keahlian', {
            'fields': ('academic_position', 'bidang_keahlian', 'research_interests')
        }),
        ('Pendidikan Formal', {
            'fields': (
                'pendidikan_s1_prodi', 'pendidikan_s1_universitas',
                'pendidikan_s2_prodi', 'pendidikan_s2_universitas',
                'pendidikan_s3_prodi', 'pendidikan_s3_universitas'
            ),
            'classes': ('collapse',)
        }),
        ('Sertifikasi', {
            'fields': (
                'nomor_sertifikat_pendidik', 'tanggal_sertifikat_pendidik',
                'sertifikasi_insinyur', 'nomor_sertifikasi_insinyur',
                'tanggal_sertifikasi_insinyur', 'tanggal_expired_sertifikasi_insinyur'
            ),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ['name', 'nim', 'angkatan', 'status', 'program_studi']
    list_filter = ['status', 'jenis_pendaftaran', 'angkatan', 'program_studi']
    search_fields = ['name', 'nim']
    readonly_fields = ['created_at', 'updated_at', 'person_type']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': ('name', 'nim', 'program_studi', 'person_type')
        }),
        ('Status & Pendaftaran', {
            'fields': ('status', 'jenis_pendaftaran', 'angkatan')
        }),
        ('Akademik', {
            'fields': ('tgl_masuk', 'tgl_lulus', 'ipk', 'total_credits_completed')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Alumni)
class AlumniAdmin(admin.ModelAdmin):
    list_display = ['name', 'nim', 'angkatan', 'tgl_lulus', 'program_studi']
    list_filter = ['angkatan', 'tgl_lulus', 'program_studi']
    search_fields = ['name', 'nim']
    readonly_fields = ['created_at', 'updated_at', 'person_type', 'status']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': ('name', 'nim', 'program_studi', 'person_type', 'status')
        }),
        ('Alumni Info', {
            'fields': ('angkatan', 'tgl_masuk', 'tgl_lulus', 'ipk')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Mitra)
class MitraAdmin(admin.ModelAdmin):
    list_display = ['nama_mitra', 'jenis_mitra', 'kota', 'negara', 'contact_person']
    list_filter = ['jenis_mitra', 'negara', 'created_at']
    search_fields = ['nama_mitra', 'contact_person', 'email']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Mitra', {
            'fields': ('nama_mitra', 'jenis_mitra', 'deskripsi')
        }),
        ('Lokasi', {
            'fields': ('alamat', 'kota', 'provinsi', 'negara')
        }),
        ('Kontak', {
            'fields': ('contact_person', 'email', 'phone', 'website')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
