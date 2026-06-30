from django.contrib import admin
from .models import PublikasiDosen, Publikasi, Paten, HKI


@admin.register(PublikasiDosen)
class PublikasiDosenAdmin(admin.ModelAdmin):
    list_display = [
        'judul',
        'jenis',
        'author_dosen',
        'author_position',
        'tahun_publikasi',
        'output_status',
        'is_scopus',
        'is_wos'
    ]
    list_filter = [
        'jenis',
        'tahun_publikasi',
        'author_position',
        'output_status',
        'is_scopus',
        'is_wos',
        'is_commercialized'
    ]
    search_fields = ['judul', 'author_dosen__name', 'nama_jurnal_konferensi', 'doi']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': (
                'judul',
                'jenis',
                'tahun_publikasi',
                'tahun_akademik',
                'author_dosen',
                'author_position'
            )
        }),
        ('Kegiatan Penelitian', {
            'fields': ('kegiatan_dosen',)
        }),
        ('Detail Jurnal/Konferensi', {
            'fields': (
                'nama_jurnal_konferensi',
                'volume_issue',
                'page_range',
                'doi',
                'issn_isbn'
            ),
            'classes': ('collapse',)
        }),
        ('Indexing', {
            'fields': (
                'is_scopus',
                'is_wos',
                'sinta_rank',
                'citation_count'
            ),
            'classes': ('collapse',)
        }),
        ('Informasi HKI', {
            'fields': (
                'nomor_identitas',
                'keterangan',
                'tanggal_perolehan',
                'inventor_author'
            ),
            'classes': ('collapse',)
        }),
        ('Komersialisasi', {
            'fields': (
                'is_commercialized',
                'commercialization_details',
                'industry_partner',
                'output_status'
            ),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Publikasi)
class PublikasiAdmin(admin.ModelAdmin):
    list_display = [
        'judul',
        'jenis',
        'author_dosen',
        'author_position',
        'tahun_publikasi',
        'output_status',
        'is_scopus',
        'is_wos'
    ]
    list_filter = [
        'jenis',
        'tahun_publikasi',
        'author_position',
        'output_status',
        'is_scopus',
        'is_wos',
        'is_commercialized'
    ]
    search_fields = ['judul', 'author_dosen__name', 'nama_jurnal_konferensi', 'doi']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': (
                'judul',
                'jenis',
                'tahun_publikasi',
                'tahun_akademik',
                'author_dosen',
                'author_position'
            )
        }),
        ('Kegiatan Penelitian', {
            'fields': ('kegiatan_dosen',)
        }),
        ('Detail Jurnal/Konferensi', {
            'fields': (
                'nama_jurnal_konferensi',
                'volume_issue',
                'page_range',
                'doi',
                'issn_isbn'
            ),
            'classes': ('collapse',)
        }),
        ('Indexing', {
            'fields': (
                'is_scopus',
                'is_wos',
                'sinta_rank',
                'citation_count'
            ),
            'classes': ('collapse',)
        }),
        ('Informasi HKI', {
            'fields': (
                'nomor_identitas',
                'keterangan',
                'tanggal_perolehan',
                'inventor_author'
            ),
            'classes': ('collapse',)
        }),
        ('Komersialisasi', {
            'fields': (
                'is_commercialized',
                'commercialization_details',
                'industry_partner',
                'output_status'
            ),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Paten)
class PatenAdmin(admin.ModelAdmin):
    list_display = [
        'judul',
        'jenis',
        'author_dosen',
        'author_position',
        'tahun_publikasi',
        'nomor_identitas',
        'is_commercialized',
        'output_status'
    ]
    list_filter = [
        'jenis',
        'tahun_publikasi',
        'author_position',
        'is_commercialized',
        'output_status'
    ]
    search_fields = ['judul', 'author_dosen__name', 'nomor_identitas']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': (
                'judul',
                'jenis',
                'tahun_publikasi',
                'tahun_akademik',
                'author_dosen',
                'author_position'
            )
        }),
        ('Kegiatan Penelitian', {
            'fields': ('kegiatan_dosen',)
        }),
        ('Informasi Paten', {
            'fields': (
                'nomor_identitas',
                'keterangan',
                'tanggal_perolehan',
                'inventor_author'
            )
        }),
        ('Komersialisasi', {
            'fields': (
                'is_commercialized',
                'commercialization_details',
                'industry_partner',
                'output_status'
            )
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(HKI)
class HKIAdmin(admin.ModelAdmin):
    list_display = [
        'judul',
        'jenis',
        'author_dosen',
        'author_position',
        'tahun_publikasi',
        'nomor_identitas',
        'output_status'
    ]
    list_filter = [
        'tahun_publikasi',
        'author_position',
        'output_status'
    ]
    search_fields = ['judul', 'author_dosen__name', 'nomor_identitas']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Dasar', {
            'fields': (
                'judul',
                'jenis',
                'tahun_publikasi',
                'tahun_akademik',
                'author_dosen',
                'author_position'
            )
        }),
        ('Kegiatan Penelitian', {
            'fields': ('kegiatan_dosen',)
        }),
        ('Informasi HKI/Hakcipta', {
            'fields': (
                'nomor_identitas',
                'keterangan',
                'tanggal_perolehan',
                'inventor_author'
            )
        }),
        ('Status', {
            'fields': ('output_status',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
