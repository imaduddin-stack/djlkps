from django.contrib import admin
from .models import (
    Sarpras,
)


@admin.register(Sarpras)
class SarprasAdmin(admin.ModelAdmin):
    list_display = [
        'nama_prasarana',
        'jumlah_prasarana',
        'jenis_fasilitas',
        'kondisi',
        'kepemilikan',
        'logbook',
        'program_studi'
    ]
    list_filter = [
        'jenis_fasilitas',
        'kondisi',
        'kepemilikan',
        'logbook',
        'program_studi'
    ]
    search_fields = ['nama_prasarana', 'nama_sarana', 'program_studi__nama_ps']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': (
                'program_studi',
                'nama_prasarana',
                'jumlah_prasarana',
                'nama_sarana',
                'jenis_fasilitas'
            )
        }),
        ('Kondisi & Status', {
            'fields': (
                'kondisi',
                'logbook',
                'kepemilikan'
            )
        }),
        ('Penggunaan & Standar', {
            'fields': (
                'rata_rata_waktu_penggunaan',
                'standar_minimal',
                'yang_dimiliki_upps'
            ),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

# TODO: Fix proxy models FasilitasAkademik, MediaPembelajaran, FasilitasNonAkademik
# They currently have model fields which is not allowed for proxy models
