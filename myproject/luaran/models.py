from django.db import models
from dokumen.models import BuktiKegiatanMixin

class PublikasiDosen(BuktiKegiatanMixin):
    judul = models.CharField(max_length=500)
    # Tambahkan field lain sesuai kebutuhan nanti

    class Meta:
        db_table = 'publikasi_dosen'
        verbose_name = 'Publikasi Dosen'
        verbose_name_plural = 'Publikasi Dosen'

    def __str__(self):
        return self.judul
