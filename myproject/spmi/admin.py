from django.contrib import admin
from .models import DokumenSPMI, BukuSPMI, PelaksanaanSPMI


@admin.register(DokumenSPMI)
class DokumenSPMIAdmin(admin.ModelAdmin):
    list_display = [
        'no_dokumen',
        'tanggal_dokumen',
        'program_studi',
        'created_at'
    ]
    list_filter = [
        'program_studi',
        'tanggal_dokumen'
    ]
    search_fields = ['no_dokumen', 'program_studi__nama_ps']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'tanggal_dokumen'

    fieldsets = (
        ('Informasi Dokumen', {
            'fields': (
                'program_studi',
                'no_dokumen',
                'tanggal_dokumen'
            )
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(BukuSPMI)
class BukuSPMIAdmin(admin.ModelAdmin):
    list_display = [
        'no_dokumen',
        'judul_dokumen',
        'jenis_buku',
        'tanggal_dokumen',
        'program_studi'
    ]
    list_filter = [
        'jenis_buku',
        'tanggal_dokumen',
        'program_studi'
    ]
    search_fields = ['no_dokumen', 'judul_dokumen', 'program_studi__nama_ps']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'tanggal_dokumen'

    fieldsets = (
        ('Informasi Dokumen', {
            'fields': (
                'program_studi',
                'no_dokumen',
                'tanggal_dokumen',
                'jenis_buku'
            )
        }),
        ('Detail Dokumen', {
            'fields': (
                'judul_dokumen',
                'deskripsi',
                'link_dokumen'
            )
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(PelaksanaanSPMI)
class PelaksanaanSPMIAdmin(admin.ModelAdmin):
    list_display = [
        'no_dokumen',
        'jenis_pelaksanaan',
        'jenis_evidence',
        'tanggal_mulai',
        'tanggal_selesai',
        'program_studi'
    ]
    list_filter = [
        'jenis_pelaksanaan',
        'jenis_evidence',
        'tanggal_dokumen',
        'program_studi'
    ]
    search_fields = ['no_dokumen', 'deskripsi_pelaksanaan', 'program_studi__nama_ps']
    readonly_fields = ['created_at', 'updated_at', 'evidence_count']
    date_hierarchy = 'tanggal_dokumen'

    fieldsets = (
        ('Informasi Dokumen', {
            'fields': (
                'program_studi',
                'no_dokumen',
                'tanggal_dokumen'
            )
        }),
        ('Tahap & Jenis', {
            'fields': (
                'jenis_pelaksanaan',
                'jenis_evidence'
            )
        }),
        ('Detail Pelaksanaan', {
            'fields': (
                'deskripsi_pelaksanaan',
                'tanggal_mulai',
                'tanggal_selesai',
                'evidence_count'
            )
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

    def evidence_count(self, obj):
        """Tampilkan jumlah evidence yang terlampir"""
        return f"{obj.get_evidence_count()} dokumen"
    evidence_count.short_description = 'Jumlah Evidence'
