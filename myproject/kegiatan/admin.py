from django.contrib import admin
from .models import PenelitianDosen, PengabdianDosen, Kerjasama


class KegiatanDosenAdminBase(admin.ModelAdmin):
    """Base admin class untuk Kegiatan Dosen"""
    list_display = [
        'judul',
        'mitra',
        'tanggal_mulai',
        'tanggal_selesai',
        'sumber_dana',
        'dana_total'
    ]
    list_filter = [
        'jenis',
        'sumber_dana',
        'kesesuian_kompetensi_inti_ps',
        'tanggal_mulai'
    ]
    search_fields = ['judul', 'mitra__nama_mitra', 'bidang_ilmu']
    readonly_fields = ['created_at', 'updated_at']
    filter_horizontal = ['dosen']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': ('judul', 'jenis', 'deskripsi')
        }),
        ('Mitra & Kolaborasi', {
            'fields': ('mitra',)
        }),
        ('Jadwal', {
            'fields': ('tanggal_mulai', 'tanggal_selesai')
        }),
        ('Keuangan & Sumber Dana', {
            'fields': ('sumber_dana', 'dana_total')
        }),
        ('Detail Kegiatan', {
            'fields': (
                'bidang_ilmu',
                'kesesuian_kompetensi_inti_ps',
                'dosen'
            )
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(PenelitianDosen)
class PenelitianDosenAdmin(KegiatanDosenAdminBase):
    pass


@admin.register(PengabdianDosen)
class PengabdianDosenAdmin(KegiatanDosenAdminBase):
    pass


@admin.register(Kerjasama)
class KerjasamaAdmin(admin.ModelAdmin):
    list_display = ['judul_kegiatan', 'nama_mitra', 'created_at']
    list_filter = ['created_at']
    search_fields = ['judul_kegiatan', 'nama_mitra']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Kerjasama', {
            'fields': ('nama_mitra', 'judul_kegiatan')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

