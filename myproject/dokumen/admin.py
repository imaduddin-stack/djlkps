from django.contrib import admin
from .models import (
    Dokumen,
    EvidenceKegiatan,
    EvidencePublikasi,
    EvidenceKerjasama,
    EvidencePerson,
    EvidenceProgramStudi,
    EvidenceMitra,
    EvidenceSarpras,
)


@admin.register(Dokumen)
class DokumenAdmin(admin.ModelAdmin):
    list_display = [
        'judul',
        'jenis_dokumen',
        'review_status',
        'is_valid',
        'created_by',
        'created_at'
    ]
    list_filter = [
        'jenis_dokumen',
        'review_status',
        'is_valid',
        'created_at'
    ]
    search_fields = ['judul', 'created_by__name']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Informasi Dokumen', {
            'fields': (
                'judul',
                'nama_file',
                'jenis_dokumen',
                'deskripsi'
            )
        }),
        ('File & Storage', {
            'fields': (
                'link_gdrive',
                'file_size',
                'mime_type'
            ),
            'classes': ('collapse',)
        }),
        ('Review & Status', {
            'fields': (
                'is_valid',
                'review_status',
                'reviewed_by',
                'reviewed_at',
                'review_notes'
            )
        }),
        ('Metadata', {
            'fields': (
                'created_by',
                'expired_at',
                'created_at',
                'updated_at'
            ),
            'classes': ('collapse',)
        })
    )


# ============================================================================
# JUNCTION MODELS - READ ONLY
# ============================================================================

class EvidenceAdminBase(admin.ModelAdmin):
    """Base admin untuk Evidence junction models"""
    list_display = ['get_dokumen', 'get_entity', 'created_at']
    readonly_fields = ['created_at']
    search_fields = ['evidence__judul']

    fieldsets = (
        ('Link Dokumen', {
            'fields': ('evidence',)
        }),
        ('Deskripsi', {
            'fields': ('deskripsi_link',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )

    def get_dokumen(self, obj):
        return obj.evidence.judul
    get_dokumen.short_description = 'Dokumen'


@admin.register(EvidenceKegiatan)
class EvidenceKegiatanAdmin(EvidenceAdminBase):
    list_display = ['get_dokumen', 'kegiatan_dosen', 'created_at']

    def get_entity(self, obj):
        return obj.kegiatan_dosen.judul
    get_entity.short_description = 'Kegiatan'


@admin.register(EvidencePublikasi)
class EvidencePublikasiAdmin(EvidenceAdminBase):
    list_display = ['get_dokumen', 'publikasi_dosen', 'created_at']

    def get_entity(self, obj):
        return obj.publikasi_dosen.judul
    get_entity.short_description = 'Publikasi'


@admin.register(EvidenceKerjasama)
class EvidenceKerjasamaAdmin(EvidenceAdminBase):
    list_display = ['get_dokumen', 'kerjasama', 'created_at']

    def get_entity(self, obj):
        return obj.kerjasama.judul_kegiatan
    get_entity.short_description = 'Kerjasama'


@admin.register(EvidencePerson)
class EvidencePersonAdmin(EvidenceAdminBase):
    list_display = ['get_dokumen', 'person', 'created_at']

    def get_entity(self, obj):
        return obj.person.name
    get_entity.short_description = 'Person'


@admin.register(EvidenceProgramStudi)
class EvidenceProgramStudiAdmin(EvidenceAdminBase):
    list_display = ['get_dokumen', 'program_studi', 'created_at']

    def get_entity(self, obj):
        return obj.program_studi.nama_ps
    get_entity.short_description = 'Program Studi'


@admin.register(EvidenceMitra)
class EvidenceMitraAdmin(EvidenceAdminBase):
    list_display = ['get_dokumen', 'mitra', 'created_at']

    def get_entity(self, obj):
        return obj.mitra.nama_mitra
    get_entity.short_description = 'Mitra'


@admin.register(EvidenceSarpras)
class EvidenceSarprasAdmin(EvidenceAdminBase):
    list_display = ['get_dokumen', 'sarpras', 'created_at']

    def get_entity(self, obj):
        return obj.sarpras.nama_prasarana
    get_entity.short_description = 'Sarana Prasarana'
