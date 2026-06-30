from django.db import models
from dokumen.models import BuktiKegiatanMixin


class Kondisi(models.TextChoices):
    """Kondisi sarana prasarana"""
    TERAWAT = 'Terawat', 'Terawat'
    TIDAK_TERAWAT = 'Tidak Terawat', 'Tidak Terawat'


class Logbook(models.TextChoices):
    """Ketersediaan logbook"""
    ADA = 'Ada', 'Ada'
    TIDAK_ADA = 'Tidak Ada', 'Tidak Ada'


class Kepemilikan(models.TextChoices):
    """Status kepemilikan sarana prasarana"""
    SENDIRI = 'Sendiri', 'Sendiri'
    SEWA = 'Sewa', 'Sewa'


class JenisFasilitas(models.TextChoices):
    """Jenis fasilitas utama"""
    PENUNJANG_AKADEMIK = 'Penunjang Akademik', 'Penunjang Akademik'
    MEDIA_PEMBELAJARAN = 'Media Pembelajaran', 'Media Pembelajaran'
    FASILITAS_NON_AKADEMIK = 'Fasilitas Non Akademik', 'Fasilitas Non Akademik'


class Sarpras(BuktiKegiatanMixin):
    """
    Base model untuk Sarana dan Prasarana.
    Mencakup semua jenis fasilitas akademik dan non-akademik.
    """

    # FK Relations
    program_studi = models.ForeignKey(
        'profil.ProgramStudi',
        on_delete=models.CASCADE,
        related_name='sarpras_items'
    )

    # Informasi Dasar
    nama_prasarana = models.CharField(max_length=255)
    jumlah_prasarana = models.IntegerField()
    nama_sarana = models.CharField(
        max_length=500,
        help_text="Nama sarana/alat/peraga (deskripsi detail)"
    )

    # Kondisi & Status
    kondisi = models.CharField(
        max_length=20,
        choices=Kondisi.choices,
        default=Kondisi.TERAWAT
    )
    logbook = models.CharField(
        max_length=20,
        choices=Logbook.choices,
        default=Logbook.TIDAK_ADA,
        help_text="Diisi oleh Pengusul Vokasi"
    )

    # Penggunaan
    rata_rata_waktu_penggunaan = models.IntegerField(
        blank=True,
        null=True,
        help_text="Dalam satuan Jam/Minggu"
    )

    # Standar & Kepemilikan
    standar_minimal = models.TextField(blank=True, null=True)
    yang_dimiliki_upps = models.TextField(blank=True, null=True)
    kepemilikan = models.CharField(
        max_length=20,
        choices=Kepemilikan.choices,
        default=Kepemilikan.SENDIRI
    )

    # Jenis Fasilitas
    jenis_fasilitas = models.CharField(
        max_length=30,
        choices=JenisFasilitas.choices
    )

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'sarpras'
        verbose_name = 'Sarana Prasarana'
        verbose_name_plural = 'Sarana Prasarana'
        ordering = ['program_studi', 'nama_prasarana']
        indexes = [
            models.Index(fields=['program_studi', 'jenis_fasilitas']),
            models.Index(fields=['kondisi']),
            models.Index(fields=['kepemilikan']),
        ]

    def __str__(self):
        return f"{self.nama_prasarana} ({self.get_jenis_fasilitas_display()})"

    def is_terawat(self):
        """Cek apakah fasilitas dalam kondisi terawat"""
        return self.kondisi == Kondisi.TERAWAT

    def has_logbook(self):
        """Cek apakah fasilitas memiliki logbook"""
        return self.logbook == Logbook.ADA

    def is_owned(self):
        """Cek apakah fasilitas adalah milik sendiri"""
        return self.kepemilikan == Kepemilikan.SENDIRI


# ============================================================================
# FASILITAS AKADEMIK
# ============================================================================

class JenisFasilitasAkademik(models.TextChoices):
    """Jenis fasilitas akademik"""
    RUANG_KELAS = 'Ruang Kelas', 'Ruang Kelas'
    LABORATORIUM = 'Laboratorium', 'Laboratorium'
    PERPUSTAKAAN = 'Perpustakaan', 'Perpustakaan'


class FasilitasAkademikManager(models.Manager):
    """Custom manager untuk Fasilitas Akademik"""

    def get_queryset(self):
        return super().get_queryset().filter(
            jenis_fasilitas=JenisFasilitas.PENUNJANG_AKADEMIK
        )

    def ruang_kelas(self):
        """Filter ruang kelas"""
        return self.filter(jenis_akademik=JenisFasilitasAkademik.RUANG_KELAS)

    def laboratorium(self):
        """Filter laboratorium"""
        return self.filter(jenis_akademik=JenisFasilitasAkademik.LABORATORIUM)

    def perpustakaan(self):
        """Filter perpustakaan"""
        return self.filter(jenis_akademik=JenisFasilitasAkademik.PERPUSTAKAAN)

    def terawat(self):
        """Filter fasilitas yang terawat"""
        return self.filter(kondisi=Kondisi.TERAWAT)

    def tidak_terawat(self):
        """Filter fasilitas yang tidak terawat"""
        return self.filter(kondisi=Kondisi.TIDAK_TERAWAT)

    def milik_sendiri(self):
        """Filter fasilitas milik sendiri"""
        return self.filter(kepemilikan=Kepemilikan.SENDIRI)

    def sewa(self):
        """Filter fasilitas sewa"""
        return self.filter(kepemilikan=Kepemilikan.SEWA)


# class FasilitasAkademik(Sarpras):
#     """
#     Proxy model untuk Fasilitas Penunjang Akademik.
#     Jenis: Ruang Kelas, Laboratorium, Perpustakaan
#     """
#
#     jenis_akademik = models.CharField(
#         max_length=50,
#         choices=JenisFasilitasAkademik.choices,
#         default=JenisFasilitasAkademik.RUANG_KELAS
#     )
#
#     objects = FasilitasAkademikManager()
#
#     class Meta:
#         proxy = True
#         verbose_name = 'Fasilitas Akademik'
#         verbose_name_plural = 'Fasilitas Akademik'


# ============================================================================
# MEDIA PEMBELAJARAN
# ============================================================================

class JenisMediaPembelajaran(models.TextChoices):
    """Jenis media pembelajaran"""
    MEDIA_BELAJAR = 'Media Belajar', 'Media Belajar'
    PERANGKAT_ELEKTRONIK = 'Perangkat Elektronik', 'Perangkat Elektronik'
    ALAT_LAB = 'Alat Lab', 'Alat Lab'


class MediaPembelajaranManager(models.Manager):
    """Custom manager untuk Media Pembelajaran"""

    def get_queryset(self):
        return super().get_queryset().filter(
            jenis_fasilitas=JenisFasilitas.MEDIA_PEMBELAJARAN
        )

    def media_belajar(self):
        """Filter media belajar"""
        return self.filter(jenis_media=JenisMediaPembelajaran.MEDIA_BELAJAR)

    def perangkat_elektronik(self):
        """Filter perangkat elektronik"""
        return self.filter(jenis_media=JenisMediaPembelajaran.PERANGKAT_ELEKTRONIK)

    def alat_lab(self):
        """Filter alat lab"""
        return self.filter(jenis_media=JenisMediaPembelajaran.ALAT_LAB)

    def terawat(self):
        """Filter media yang terawat"""
        return self.filter(kondisi=Kondisi.TERAWAT)

    def tidak_terawat(self):
        """Filter media yang tidak terawat"""
        return self.filter(kondisi=Kondisi.TIDAK_TERAWAT)

    def high_usage(self, jam_per_minggu=10):
        """Filter media dengan penggunaan tinggi"""
        return self.filter(rata_rata_waktu_penggunaan__gte=jam_per_minggu)

    def milik_sendiri(self):
        """Filter media milik sendiri"""
        return self.filter(kepemilikan=Kepemilikan.SENDIRI)

    def sewa(self):
        """Filter media sewa"""
        return self.filter(kepemilikan=Kepemilikan.SEWA)


# class MediaPembelajaran(Sarpras):
#     """
#     Proxy model untuk Media Pembelajaran.
#     Jenis: Media Belajar, Perangkat Elektronik, Alat Lab
#     """
#
#     jenis_media = models.CharField(
#         max_length=50,
#         choices=JenisMediaPembelajaran.choices,
#         default=JenisMediaPembelajaran.MEDIA_BELAJAR
#     )
#
#     objects = MediaPembelajaranManager()
#
#     class Meta:
#         proxy = True
#         verbose_name = 'Media Pembelajaran'
#         verbose_name_plural = 'Media Pembelajaran'


# ============================================================================
# FASILITAS NON-AKADEMIK
# ============================================================================

class JenisFasilitasNonAkademik(models.TextChoices):
    """Jenis fasilitas non-akademik"""
    PUSAT_KESEHATAN = 'Pusat Kesehatan', 'Pusat Kesehatan'
    PUSAT_LAYANAN_KONSELING = 'Pusat Layanan Konseling', 'Pusat Layanan Konseling'
    PUSAT_LAYANAN_KARIR = 'Pusat Layanan Karir', 'Pusat Layanan Karir'
    FASILITAS_IBADAH = 'Fasilitas Ibadah', 'Fasilitas Ibadah'


class FasilitasNonAkademikManager(models.Manager):
    """Custom manager untuk Fasilitas Non-Akademik"""

    def get_queryset(self):
        return super().get_queryset().filter(
            jenis_fasilitas=JenisFasilitas.FASILITAS_NON_AKADEMIK
        )

    def pusat_kesehatan(self):
        """Filter pusat kesehatan"""
        return self.filter(jenis_non_akademik=JenisFasilitasNonAkademik.PUSAT_KESEHATAN)

    def layanan_konseling(self):
        """Filter layanan konseling"""
        return self.filter(jenis_non_akademik=JenisFasilitasNonAkademik.PUSAT_LAYANAN_KONSELING)

    def layanan_karir(self):
        """Filter layanan karir"""
        return self.filter(jenis_non_akademik=JenisFasilitasNonAkademik.PUSAT_LAYANAN_KARIR)

    def fasilitas_ibadah(self):
        """Filter fasilitas ibadah"""
        return self.filter(jenis_non_akademik=JenisFasilitasNonAkademik.FASILITAS_IBADAH)

    def terawat(self):
        """Filter fasilitas yang terawat"""
        return self.filter(kondisi=Kondisi.TERAWAT)

    def tidak_terawat(self):
        """Filter fasilitas yang tidak terawat"""
        return self.filter(kondisi=Kondisi.TIDAK_TERAWAT)

    def milik_sendiri(self):
        """Filter fasilitas milik sendiri"""
        return self.filter(kepemilikan=Kepemilikan.SENDIRI)

    def sewa(self):
        """Filter fasilitas sewa"""
        return self.filter(kepemilikan=Kepemilikan.SEWA)


# class FasilitasNonAkademik(Sarpras):
#     """
#     Proxy model untuk Fasilitas Non-Akademik.
#     Jenis: Pusat Kesehatan, Layanan Konseling, Layanan Karir, Fasilitas Ibadah
#     """
#
#     jenis_non_akademik = models.CharField(
#         max_length=50,
#         choices=JenisFasilitasNonAkademik.choices,
#         default=JenisFasilitasNonAkademik.PUSAT_KESEHATAN
#     )
#
#     objects = FasilitasNonAkademikManager()
#
#     class Meta:
#         proxy = True
#         verbose_name = 'Fasilitas Non-Akademik'
#         verbose_name_plural = 'Fasilitas Non-Akademik'
