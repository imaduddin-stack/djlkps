from django.db import models
from django.utils import timezone
from dokumen.models import BuktiKegiatanMixin
from profil.models import Dosen


class JenisKegiatan(models.TextChoices):
    PENELITIAN = 'Penelitian', 'Penelitian'
    PENGABDIAN = 'Pengabdian', 'Pengabdian kepada Masyarakat'


class SumberDana(models.TextChoices):
    INTERNAL = 'internal', 'Mandiri / LPPM/ PT'
    EXTERNAL = 'Nasional', 'Nasional'
    EKSTERNAL_INTERNASIONAL = 'Internasional', 'Internasional'


class KegiatanDosenManager(models.Manager):
    def penelitian(self):
        return self.get_queryset().filter(jenis=JenisKegiatan.PENELITIAN)

    def pengabdian(self):
        return self.get_queryset().filter(jenis=JenisKegiatan.PENGABDIAN)

    def aktif(self):
        return self.get_queryset().filter(tanggal_selesai__gte=timezone.now().date())


class PenelitianManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(jenis=JenisKegiatan.PENELITIAN)


class PengabdianManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(jenis=JenisKegiatan.PENGABDIAN)


class KegiatanDosen(BuktiKegiatanMixin, models.Model):
    judul = models.CharField(max_length=500)
    jenis = models.CharField(max_length=20, choices=JenisKegiatan)
    tanggal_mulai = models.DateField()
    tanggal_selesai = models.DateField()
    deskripsi = models.TextField()

    # FK Relations
    mitra = models.ForeignKey(
        'profil.Mitra',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='kegiatan_dosen'
    )

    # Metadata Kegiatan
    sumber_dana = models.CharField(max_length=30, choices=SumberDana)
    dana_total = models.DecimalField(max_digits=12, decimal_places=2)
    bidang_ilmu = models.CharField(max_length=100)
    kesesuian_kompetensi_inti_ps = models.BooleanField(default=False)
    dosen = models.ManyToManyField(Dosen, related_name='%(class)s_daftar')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = KegiatanDosenManager()

    class Meta:
        db_table = 'kegiatan_penelitiandosen'
        verbose_name = 'Kegiatan Dosen'
        verbose_name_plural = 'Kegiatan Dosen'
        indexes = [
            models.Index(fields=['jenis']),
            models.Index(fields=['tanggal_mulai']),
            models.Index(fields=['tanggal_selesai']),
        ]

    def __str__(self):
        return f"{self.get_jenis_display()}: {self.judul}"


class PenelitianDosen(KegiatanDosen):
    objects = PenelitianManager()

    class Meta:
        proxy = True
        verbose_name = "Penelitian Dosen"
        verbose_name_plural = "Daftar Penelitian Dosen"

    def save(self, *args, **kwargs):
        self.jenis = JenisKegiatan.PENELITIAN
        super().save(*args, **kwargs)


class PengabdianDosen(KegiatanDosen):
    objects = PengabdianManager()

    class Meta:
        proxy = True
        verbose_name = "Pengabdian Dosen"
        verbose_name_plural = "Daftar Pengabdian Dosen"

    def save(self, *args, **kwargs):
        self.jenis = JenisKegiatan.PENGABDIAN
        super().save(*args, **kwargs)



    

class Kerjasama(BuktiKegiatanMixin, models.Model):
    nama_mitra = models.CharField(max_length=255)
    judul_kegiatan = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'kerjasama'
        verbose_name = 'Kerjasama'
        verbose_name_plural = 'Kerjasama'

    def __str__(self):
        return f"{self.nama_mitra} - {self.judul_kegiatan}"
