from django.db import models
from dokumen.models import BuktiKegiatanMixin


class JenisPublikasi(models.TextChoices):
    """Jenis publikasi berdasarkan schema v2.5"""
    # Jurnal/Prosiding
    JURNAL_NASIONAL_TIDAK_TERAKREDITASI = 'Jurnal Nasional Tidak Terakreditasi', 'Jurnal Nasional Tidak Terakreditasi'
    JURNAL_NASIONAL_TERAKREDITASI = 'Jurnal Nasional Terakreditasi', 'Jurnal Nasional Terakreditasi'
    JURNAL_INTERNASIONAL = 'Jurnal Internasional', 'Jurnal Internasional'
    JURNAL_INTERNASIONAL_BEREPUTASI = 'Jurnal Internasional Bereputasi', 'Jurnal Internasional Bereputasi'
    PROSIDING_NASIONAL = 'Prosiding Nasional/Wilayah', 'Prosiding Nasional/Wilayah'
    PROSIDING_INTERNASIONAL_TIDAK_TERINDEKS = 'Prosiding Internasional Tidak Terindeks', 'Prosiding Internasional Tidak Terindeks'
    PROSIDING_SCOPUS_WOS = 'Prosiding Scopus/WoS Internasional', 'Prosiding Scopus/WoS Internasional'

    # HKI & Luaran
    HKI_PATEN = 'HKI-Paten', 'HKI-Paten'
    HKI_PATEN_SEDERHANA = 'HKI-Paten Sederhana', 'HKI-Paten Sederhana'
    HKI_HAKCIPTA_DESIGN = 'HKI-Hakcipta Design', 'HKI-Hakcipta Design'
    TEKNOLOGI_TEPAT_GUNA = 'Teknologi Tepat Guna', 'Teknologi Tepat Guna'
    BUKU_ISBN = 'Buku ISBN', 'Buku ISBN'
    BOOK_CHAPTER = 'Book Chapter', 'Book Chapter'


class SintaRank(models.TextChoices):
    """SINTA rank untuk publikasi"""
    RANK_1 = '1', 'Rank 1'
    RANK_2 = '2', 'Rank 2'
    RANK_3 = '3', 'Rank 3'
    RANK_4 = '4', 'Rank 4'
    RANK_5 = '5', 'Rank 5'
    RANK_6 = '6', 'Rank 6'


class OutputStatus(models.TextChoices):
    """Status output/luaran publikasi"""
    SUBMITTED = 'Submitted', 'Submitted'
    APPROVED = 'Approved', 'Approved'
    PUBLISHED = 'Published', 'Published'
    COMMERCIALIZED = 'Commercialized', 'Commercialized'


class AuthorPosition(models.TextChoices):
    """Posisi dosen dalam publikasi"""
    FIRST_AUTHOR = 'First Author', 'First Author'
    CORRESPONDING_AUTHOR = 'Corresponding Author', 'Corresponding Author'
    CO_AUTHOR = 'Co-Author', 'Co-Author'


class PublikasiManager(models.Manager):
    """Custom manager untuk query publikasi dengan berbagai filter"""

    def jurnal(self):
        """Filter hanya publikasi jurnal"""
        return self.filter(jenis__startswith='Jurnal')

    def jurnal_nasional(self):
        """Filter jurnal nasional"""
        return self.filter(jenis__contains='Jurnal Nasional')

    def jurnal_internasional(self):
        """Filter jurnal internasional"""
        return self.filter(jenis__contains='Jurnal Internasional')

    def prosiding(self):
        """Filter hanya prosiding"""
        return self.filter(jenis__startswith='Prosiding')

    def hki(self):
        """Filter hanya HKI"""
        return self.filter(jenis__startswith='HKI')

    def buku(self):
        """Filter buku (ISBN & Book Chapter)"""
        return self.filter(
            jenis__in=[
                JenisPublikasi.BUKU_ISBN,
                JenisPublikasi.BOOK_CHAPTER
            ]
        )

    def scopus_wos(self):
        """Filter publikasi Scopus/WoS"""
        return self.filter(
            models.Q(is_scopus=True) | models.Q(is_wos=True)
        )

    def published(self):
        """Filter hanya yang sudah published"""
        return self.filter(output_status=OutputStatus.PUBLISHED)

    def commercialized(self):
        """Filter publikasi yang sudah dikomersialisasi"""
        return self.filter(is_commercialized=True)

    def by_year(self, tahun):
        """Filter berdasarkan tahun publikasi"""
        return self.filter(tahun_publikasi=tahun)

    def by_author(self, person):
        """Filter berdasarkan author"""
        return self.filter(author_dosen=person)

    def by_activity(self, kegiatan_dosen):
        """Filter berdasarkan kegiatan penelitian"""
        return self.filter(kegiatan_dosen=kegiatan_dosen)

    def first_authors(self):
        """Filter publikasi dimana dosen adalah first author"""
        return self.filter(author_position=AuthorPosition.FIRST_AUTHOR)

    def corresponding_authors(self):
        """Filter publikasi dimana dosen adalah corresponding author"""
        return self.filter(author_position=AuthorPosition.CORRESPONDING_AUTHOR)

    def co_authors(self):
        """Filter publikasi dimana dosen adalah co-author"""
        return self.filter(author_position=AuthorPosition.CO_AUTHOR)

    def high_impact(self):
        """Filter publikasi high impact (Scopus/WoS + SINTA 1-3)"""
        return self.filter(
            is_scopus=True,
            sinta_rank__in=['1', '2', '3']
        )

    def by_position(self, position):
        """Filter berdasarkan posisi author"""
        return self.filter(author_position=position)


class PublikasiDosen(BuktiKegiatanMixin):
    """
    Model untuk publikasi dosen yang merupakan hasil dari kegiatan penelitian.
    Mencakup jurnal, prosiding, HKI, buku, dan luaran lainnya.
    """

    # FK Relations
    kegiatan_dosen = models.ForeignKey(
        'kegiatan.PenelitianDosen',
        on_delete=models.CASCADE,
        related_name='publikasi_dosen'
    )
    author_dosen = models.ForeignKey(
        'profil.Person',
        on_delete=models.CASCADE,
        related_name='publikasi_sebagai_author'
    )

    # Author Position Information
    author_position = models.CharField(
        max_length=25,
        choices=AuthorPosition.choices,
        default=AuthorPosition.CO_AUTHOR,
        help_text="Posisi dosen dalam publikasi ini"
    )

    # Basic Info
    judul = models.CharField(max_length=500)
    jenis = models.CharField(
        max_length=50,
        choices=JenisPublikasi.choices
    )
    tahun_publikasi = models.IntegerField()
    tahun_akademik = models.CharField(max_length=9, blank=True, null=True)

    # Jurnal/Konferensi Details
    nama_jurnal_konferensi = models.CharField(max_length=500, blank=True, null=True)
    volume_issue = models.CharField(max_length=50, blank=True, null=True)
    page_range = models.CharField(max_length=50, blank=True, null=True)
    doi = models.CharField(max_length=100, blank=True, null=True)
    issn_isbn = models.CharField(max_length=50, blank=True, null=True)

    # Indexing Info
    is_scopus = models.BooleanField(default=False)
    is_wos = models.BooleanField(default=False)
    sinta_rank = models.CharField(
        max_length=1,
        choices=SintaRank.choices,
        blank=True, null=True
    )
    citation_count = models.IntegerField(default=0)

    # HKI Info (untuk jenis HKI-*)
    nomor_identitas = models.CharField(max_length=100, blank=True, null=True)
    keterangan = models.CharField(max_length=500, blank=True, null=True)
    tanggal_perolehan = models.DateField(blank=True, null=True)
    inventor_author = models.TextField(blank=True, null=True)

    # Commercialization
    is_commercialized = models.BooleanField(default=False)
    commercialization_details = models.TextField(blank=True, null=True)
    industry_partner = models.CharField(max_length=255, blank=True, null=True)
    output_status = models.CharField(
        max_length=20,
        choices=OutputStatus.choices,
        default=OutputStatus.SUBMITTED
    )

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = PublikasiManager()

    class Meta:
        db_table = 'publikasi_dosen'
        verbose_name = 'Publikasi Dosen'
        verbose_name_plural = 'Publikasi Dosen'
        ordering = ['-tahun_publikasi', '-created_at']
        indexes = [
            models.Index(fields=['jenis']),
            models.Index(fields=['tahun_publikasi']),
            models.Index(fields=['author_dosen']),
            models.Index(fields=['kegiatan_dosen']),
            models.Index(fields=['author_position']),
            models.Index(fields=['is_scopus', 'is_wos']),
        ]

    def __str__(self):
        return f"{self.judul} ({self.jenis}) - {self.get_author_position_display()}"

    def is_jurnal(self):
        """Cek apakah publikasi adalah jurnal"""
        return self.jenis.startswith('Jurnal')

    def is_prosiding(self):
        """Cek apakah publikasi adalah prosiding"""
        return self.jenis.startswith('Prosiding')

    def is_hki(self):
        """Cek apakah publikasi adalah HKI"""
        return self.jenis.startswith('HKI')

    def is_first_author(self):
        """Cek apakah dosen adalah first author"""
        return self.author_position == AuthorPosition.FIRST_AUTHOR

    def is_corresponding_author(self):
        """Cek apakah dosen adalah corresponding author"""
        return self.author_position == AuthorPosition.CORRESPONDING_AUTHOR


class Publikasi(PublikasiDosen):
    """
    Proxy model untuk PublikasiDosen dengan custom manager.
    Memungkinkan query yang lebih intuitif dan semantic.
    """
    objects = PublikasiManager()

    class Meta:
        proxy = True
        verbose_name = 'Publikasi'
        verbose_name_plural = 'Publikasi'


class PatenManager(models.Manager):
    """Custom manager untuk Paten"""

    def get_queryset(self):
        return super().get_queryset().filter(
            jenis__in=[
                JenisPublikasi.HKI_PATEN,
                JenisPublikasi.HKI_PATEN_SEDERHANA
            ]
        )

    def paten_penuh(self):
        """Filter paten penuh"""
        return self.filter(jenis=JenisPublikasi.HKI_PATEN)

    def paten_sederhana(self):
        """Filter paten sederhana"""
        return self.filter(jenis=JenisPublikasi.HKI_PATEN_SEDERHANA)

    def commercialized(self):
        """Filter paten yang sudah dikomersialisasi"""
        return self.filter(is_commercialized=True)

    def by_inventor(self, person):
        """Filter berdasarkan inventor"""
        return self.filter(author_dosen=person)

    def by_year(self, tahun):
        """Filter berdasarkan tahun perolehan"""
        return self.filter(tahun_publikasi=tahun)


class Paten(PublikasiDosen):
    """
    Proxy model untuk Paten (HKI-Paten dan HKI-Paten Sederhana).
    """
    objects = PatenManager()

    class Meta:
        proxy = True
        verbose_name = 'Paten'
        verbose_name_plural = 'Paten'


class HKIManager(models.Manager):
    """Custom manager untuk HKI/Hakcipta"""

    def get_queryset(self):
        return super().get_queryset().filter(
            jenis__in=[
                JenisPublikasi.HKI_HAKCIPTA_DESIGN
            ]
        )

    def by_author(self, person):
        """Filter berdasarkan pencipta"""
        return self.filter(author_dosen=person)

    def by_year(self, tahun):
        """Filter berdasarkan tahun perolehan"""
        return self.filter(tahun_publikasi=tahun)


class HKI(PublikasiDosen):
    """
    Proxy model untuk HKI/Hakcipta Design.
    """
    objects = HKIManager()

    class Meta:
        proxy = True
        verbose_name = 'HKI/Hakcipta'
        verbose_name_plural = 'HKI/Hakcipta'
