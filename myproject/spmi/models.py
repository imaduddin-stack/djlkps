from django.db import models
from dokumen.models import BuktiKegiatanMixin


class DokumenSPMI(BuktiKegiatanMixin):
    """
    Base model untuk dokumen SPMI.
    Merupakan parent class untuk BukuSPMI dan PelaksanaanSPMI.
    """

    # FK Relations
    program_studi = models.ForeignKey(
        'profil.ProgramStudi',
        on_delete=models.CASCADE,
        related_name='dokumen_spmi'
    )

    # Informasi Dokumen
    no_dokumen = models.CharField(max_length=100, unique=True)
    tanggal_dokumen = models.DateField()

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'dokumen_spmi'
        verbose_name = 'Dokumen SPMI'
        verbose_name_plural = 'Dokumen SPMI'
        ordering = ['-tanggal_dokumen', '-created_at']
        indexes = [
            models.Index(fields=['program_studi', 'tanggal_dokumen']),
            models.Index(fields=['no_dokumen']),
        ]

    def __str__(self):
        return f"{self.no_dokumen} ({self.tanggal_dokumen})"


# ============================================================================
# BUKU SPMI
# ============================================================================

class JenisBukuSPMI(models.TextChoices):
    """Jenis dokumen Buku SPMI"""
    KEBIJAKAN_SPMI = 'Kebijakan SPMI', 'Kebijakan SPMI'
    PEDOMAN_PPEPP = 'Pedoman penerapan siklus PPEPP standar pendidikan tinggi dalam SPMI', \
                    'Pedoman penerapan siklus PPEPP standar pendidikan tinggi dalam SPMI'
    STANDAR_KRITERIA = 'Standar dan/atau kriteria, norma, acuan mutu penyelenggaraan pendidikan dan pengelolaan perguruan tinggi', \
                       'Standar dan/atau kriteria, norma, acuan mutu penyelenggaraan pendidikan dan pengelolaan perguruan tinggi'
    TATA_CARA_PENDOKUMENTASIAN = 'Tata cara pendokumentasian implementasi SPMI', \
                                 'Tata cara pendokumentasian implementasi SPMI'


class BukuSPMIManager(models.Manager):
    """Custom manager untuk Buku SPMI"""

    def kebijakan(self):
        """Filter kebijakan SPMI"""
        return self.filter(jenis_buku=JenisBukuSPMI.KEBIJAKAN_SPMI)

    def pedoman(self):
        """Filter pedoman PPEPP"""
        return self.filter(jenis_buku=JenisBukuSPMI.PEDOMAN_PPEPP)

    def standar_kriteria(self):
        """Filter standar dan kriteria"""
        return self.filter(jenis_buku=JenisBukuSPMI.STANDAR_KRITERIA)

    def tata_cara(self):
        """Filter tata cara pendokumentasian"""
        return self.filter(jenis_buku=JenisBukuSPMI.TATA_CARA_PENDOKUMENTASIAN)


class BukuSPMI(DokumenSPMI):
    """
    Proxy model untuk Buku SPMI.
    Jenis: Kebijakan, Pedoman, Standar & Kriteria, Tata Cara Pendokumentasian
    """

    jenis_buku = models.CharField(
        max_length=150,
        choices=JenisBukuSPMI.choices
    )

    # Informasi Dokumen
    judul_dokumen = models.CharField(max_length=500)
    deskripsi = models.TextField(blank=True, null=True)
    link_dokumen = models.URLField(max_length=500, blank=True, null=True)

    objects = BukuSPMIManager()

    class Meta:
        proxy = True
        verbose_name = 'Buku SPMI'
        verbose_name_plural = 'Buku SPMI'

    def __str__(self):
        return f"{self.no_dokumen} - {self.judul_dokumen}"


# ============================================================================
# PELAKSANAAN SPMI
# ============================================================================

class JenisPelaksanaanSPMI(models.TextChoices):
    """Jenis pelaksanaan SPMI (tahap siklus)"""
    PENETAPAN = 'Penetapan', 'Penetapan'
    PELAKSANAAN = 'Pelaksanaan', 'Pelaksanaan'
    EVALUASI = 'Evaluasi', 'Evaluasi'
    PENGENDALIAN = 'Pengendalian', 'Pengendalian'
    PENINGKATAN = 'Peningkatan', 'Peningkatan'


class JenisEvidenceSPMI(models.TextChoices):
    """Jenis bukti/evidence untuk pelaksanaan SPMI"""
    DOKUMEN = 'Dokumen', 'Dokumen'
    LAPORAN_AUDIT = 'Laporan Hasil Audit', 'Laporan Hasil Audit'
    LAPORAN_RTM = 'Laporan RTM', 'Laporan RTM'
    DOKUMEN_PENINGKATAN = 'Dokumen Peningkatan', 'Dokumen Peningkatan'


class PelaksanaanSPMIManager(models.Manager):
    """Custom manager untuk Pelaksanaan SPMI"""

    def penetapan(self):
        """Filter tahap penetapan"""
        return self.filter(jenis_pelaksanaan=JenisPelaksanaanSPMI.PENETAPAN)

    def pelaksanaan(self):
        """Filter tahap pelaksanaan"""
        return self.filter(jenis_pelaksanaan=JenisPelaksanaanSPMI.PELAKSANAAN)

    def evaluasi(self):
        """Filter tahap evaluasi"""
        return self.filter(jenis_pelaksanaan=JenisPelaksanaanSPMI.EVALUASI)

    def pengendalian(self):
        """Filter tahap pengendalian"""
        return self.filter(jenis_pelaksanaan=JenisPelaksanaanSPMI.PENGENDALIAN)

    def peningkatan(self):
        """Filter tahap peningkatan"""
        return self.filter(jenis_pelaksanaan=JenisPelaksanaanSPMI.PENINGKATAN)

    def dengan_evidence(self):
        """Filter yang memiliki evidence"""
        return self.exclude(dokumen__isnull=True).distinct()

    def by_tahun(self, tahun):
        """Filter berdasarkan tahun dokumen"""
        return self.filter(tanggal_dokumen__year=tahun)


class PelaksanaanSPMI(DokumenSPMI):
    """
    Proxy model untuk Pelaksanaan SPMI.
    Jenis: Penetapan, Pelaksanaan, Evaluasi, Pengendalian, Peningkatan
    Dengan tracking evidence/bukti pelaksanaan
    """

    jenis_pelaksanaan = models.CharField(
        max_length=20,
        choices=JenisPelaksanaanSPMI.choices
    )

    # Informasi Pelaksanaan
    deskripsi_pelaksanaan = models.TextField(blank=True, null=True)
    tanggal_mulai = models.DateField(blank=True, null=True)
    tanggal_selesai = models.DateField(blank=True, null=True)

    # Evidence Tracking
    jenis_evidence = models.CharField(
        max_length=30,
        choices=JenisEvidenceSPMI.choices,
        blank=True, null=True
    )

    objects = PelaksanaanSPMIManager()

    class Meta:
        proxy = True
        verbose_name = 'Pelaksanaan SPMI'
        verbose_name_plural = 'Pelaksanaan SPMI'

    def __str__(self):
        return f"{self.no_dokumen} - {self.get_jenis_pelaksanaan_display()}"

    def has_evidence(self):
        """Cek apakah memiliki evidence"""
        return self.dokumen.exists()

    def get_evidence_count(self):
        """Jumlah evidence yang terlampir"""
        return self.dokumen.count()
