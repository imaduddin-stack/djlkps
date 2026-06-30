from django.db import models
from dokumen.models import BuktiKegiatanMixin

class KegiatanDosen(BuktiKegiatanMixin):
    judul = models.CharField(max_length=500)
    # Tambahkan field lain sesuai kebutuhan/kegiatan nanti

    class Meta:
        db_table = 'kegiatan_dosen'
        verbose_name = 'Kegiatan Dosen'
        verbose_name_plural = 'Kegiatan Dosen'

    def __str__(self):
        return self.judul


class Kerjasama(BuktiKegiatanMixin):
    nama_mitra = models.CharField(max_length=255)
    judul_kegiatan = models.CharField(max_length=500)
    # Tambahkan field lain sesuai kebutuhan nanti

    class Meta:
        db_table = 'kerjasama'
        verbose_name = 'Kerjasama'
        verbose_name_plural = 'Kerjasama'

    def __str__(self):
        return f"{self.nama_mitra} - {self.judul_kegiatan}"
