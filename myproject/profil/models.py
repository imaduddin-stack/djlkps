from django.db import models
from django.utils import timezone
from dokumen.models import BuktiKegiatanMixin

class PersonType(models.TextChoices):
    FACULTY = 'Faculty', 'Faculty'
    STUDENT = 'Student', 'Student'

class KategoriDosen(models.TextChoices):
    TETAP = 'Dosen Tetap', 'Dosen Tetap'
    TIDAK_TETAP = 'Dosen Tidak Tetap', 'Dosen Tidak Tetap'
    LUAR_BIASA = 'Dosen Luar Biasa', 'Dosen Luar Biasa'

class TingkatPendidikan(models.TextChoices):
    SARJANA = 'Sarjana', 'Sarjana'
    SARJANA_TERAPAN = 'Sarjana Terapan', 'Sarjana Terapan'
    MAGISTER = 'Magister', 'Magister'
    MAGISTER_TERAPAN = 'Magister Terapan', 'Magister Terapan'
    DOKTOR = 'Doktor', 'Doktor'
    DOKTOR_TERAPAN = 'Doktor Terapan', 'Doktor Terapan'

class SertifikasiInsinyur(models.TextChoices):
    SKIP = 'SKIP', 'SKIP (Sertifikat Kompetensi Insinyur Profesional)'
    STRI = 'STRI', 'STRI (Surat Tanda Registrasi Insinyur)'

class MahasiswaStatus(models.TextChoices):
    AKTIF = 'Aktif', 'Aktif'
    LULUS = 'Lulus', 'Lulus'
    KELUAR = 'Keluar', 'Keluar'
    UNDUR = 'Undur', 'Undur'

class JenisPendaftaran(models.TextChoices):
    REGULAR = 'Regular', 'Regular'
    ASING = 'Asing', 'Asing'
    ALIH_KREDIT = 'Alih Kredit', 'Alih Kredit'

class PsStatus(models.TextChoices):
    AKREDITASI = 'Akreditasi', 'Akreditasi'
    SERTIFIKASI = 'Sertifikasi', 'Sertifikasi'
    EVALUASI_DIRI = 'Evaluasi Diri', 'Evaluasi Diri'


class ProgramStudi(BuktiKegiatanMixin):
    nama_ps = models.CharField(max_length=255, unique=True)
    status_peringkat = models.CharField(max_length=50, choices=PsStatus.choices)
    sk_number = models.CharField(max_length=100, blank=True, null=True)
    sk_date = models.DateField(blank=True, null=True)
    expiry_date = models.DateField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'program_studi'
        verbose_name = 'Program Studi'
        verbose_name_plural = 'Program Studi'

    def __str__(self):
        return self.nama_ps


# --- Base Person Model ---

class Person(BuktiKegiatanMixin):
    program_studi = models.ForeignKey(
        ProgramStudi,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='persons'
    )
    person_type = models.CharField(
        max_length=20,
        choices=PersonType.choices,
        default=PersonType.FACULTY
    )

    # ═══ DATA UMUM ═══
    name = models.CharField(max_length=255)
    # email = models.EmailField(unique=True, null=True, blank=True)
    # phone = models.CharField(max_length=20, null=True, blank=True)
    # address = models.TextField(null=True, blank=True)
    # city = models.CharField(max_length=100, null=True, blank=True)
    # province = models.CharField(max_length=100, null=True, blank=True)

    # ═══ FACULTY-SPECIFIC ═══
    # nip = models.CharField(max_length=50, unique=True, null=True, blank=True)
    nidn = models.CharField(max_length=50, unique=True, null=True, blank=True)
    nidk = models.CharField(max_length=50, unique=True, null=True, blank=True)
    # nuptk = models.CharField(max_length=50, unique=True, null=True, blank=True)
    kategori_dosen = models.CharField(
        max_length=50,
        choices=KategoriDosen.choices,
        null=True,
        blank=True
    )
    academic_position = models.CharField(max_length=100, null=True, blank=True)
    # education_background = models.TextField(null=True, blank=True)
    # qualification_summary = models.TextField(null=True, blank=True)
    research_interests = models.TextField(null=True, blank=True)

    # ═══ PENDIDIKAN FORMAL (S1, S2, S3) ═══
    pendidikan_s1_prodi = models.CharField(max_length=255, null=True, blank=True)
    # pendidikan_s1_bidang = models.CharField(max_length=255, null=True, blank=True)
    pendidikan_s1_universitas = models.CharField(max_length=255, null=True, blank=True)
    
    pendidikan_s2_prodi = models.CharField(max_length=255, null=True, blank=True)
    # pendidikan_s2_bidang = models.CharField(max_length=255, null=True, blank=True)
    pendidikan_s2_universitas = models.CharField(max_length=255, null=True, blank=True)
    
    pendidikan_s3_prodi = models.CharField(max_length=255, null=True, blank=True)
    # pendidikan_s3_bidang = models.CharField(max_length=255, null=True, blank=True)
    pendidikan_s3_universitas = models.CharField(max_length=255, null=True, blank=True)

    # ═══ BIDANG KEAHLIAN & INDUSTRI ═══
    bidang_keahlian = models.CharField(max_length=500, null=True, blank=True)
    perusahaan_industri = models.CharField(max_length=255, null=True, blank=True)
    kesesuaian_kompetensi_inti_ps = models.TextField(null=True, blank=True)

    # ═══ SERTIFIKAT PENDIDIK PROFESIONAL ═══
    nomor_sertifikat_pendidik = models.CharField(max_length=100, null=True, blank=True)
    tanggal_sertifikat_pendidik = models.DateField(null=True, blank=True)

    # ═══ SERTIFIKASI KOMPETENSI/PROFESI/INDUSTRI ═══
    bidang_sertifikasi_kompetensi = models.CharField(max_length=255, null=True, blank=True)
    lembaga_penerbit_sertifikasi_kompetensi = models.CharField(max_length=255, null=True, blank=True)
    nomor_sertifikasi_kompetensi = models.CharField(max_length=100, null=True, blank=True)
    tanggal_sertifikasi_kompetensi = models.DateField(null=True, blank=True)

    # ═══ SERTIFIKAT KEINSINYURAN ═══
    sertifikasi_insinyur = models.CharField(
        max_length=50,
        choices=SertifikasiInsinyur.choices,
        null=True,
        blank=True
    )
    nomor_sertifikasi_insinyur = models.CharField(max_length=100, null=True, blank=True)
    tanggal_sertifikasi_insinyur = models.DateField(null=True, blank=True)
    tanggal_expired_sertifikasi_insinyur = models.DateField(null=True, blank=True)

    # ═══ STUDENT-SPECIFIC ═══
    nim = models.CharField(max_length=20, unique=True, null=True, blank=True)
    status = models.CharField(
        max_length=50,
        choices=MahasiswaStatus.choices,
        default=MahasiswaStatus.AKTIF
    )
    jenis_pendaftaran = models.CharField(
        max_length=50,
        choices=JenisPendaftaran.choices,
        null=True,
        blank=True
    )
    angkatan = models.SmallIntegerField(null=True, blank=True)
    tgl_masuk = models.DateField(null=True, blank=True)
    tgl_lulus = models.DateField(null=True, blank=True)
    ipk = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    total_credits_completed = models.SmallIntegerField(default=0)
    total_credits_required = models.SmallIntegerField(default=144)

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'persons'
        verbose_name = 'Person'
        verbose_name_plural = 'Persons'

    def __str__(self):
        return f"{self.name} ({self.person_type})"

    def save(self, *args, **kwargs):
        # Mahasiswa otomatis berubah menjadi alumni jika tanggal lulus terisi.
        if self.person_type == PersonType.STUDENT:
            if self.tgl_lulus is not None:
                self.status = MahasiswaStatus.LULUS
        super().save(*args, **kwargs)


# --- Custom Managers for Proxy Models ---

class DosenManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(person_type=PersonType.FACULTY)


class MahasiswaManager(models.Manager):
    def get_queryset(self):
        # Mengembalikan student yang belum lulus
        return super().get_queryset().filter(
            person_type=PersonType.STUDENT
        ).exclude(status=MahasiswaStatus.LULUS)


class AlumniManager(models.Manager):
    def get_queryset(self):
        # Mengembalikan student yang sudah lulus
        return super().get_queryset().filter(
            person_type=PersonType.STUDENT,
            status=MahasiswaStatus.LULUS
        )


# --- Proxy Models (Tidak membuat tabel baru, menggunakan data/tabel 'persons' yang sama) ---

class Dosen(Person):
    objects = DosenManager()

    class Meta:
        proxy = True
        verbose_name = 'Dosen'
        verbose_name_plural = 'Dosen'

    def save(self, *args, **kwargs):
        self.person_type = PersonType.FACULTY
        super().save(*args, **kwargs)


class Mahasiswa(Person):
    objects = MahasiswaManager()

    class Meta:
        proxy = True
        verbose_name = 'Mahasiswa'
        verbose_name_plural = 'Mahasiswa'

    def save(self, *args, **kwargs):
        self.person_type = PersonType.STUDENT
        super().save(*args, **kwargs)


class Alumni(Person):
    objects = AlumniManager()

    class Meta:
        proxy = True
        verbose_name = 'Alumni'
        verbose_name_plural = 'Alumni'

    def save(self, *args, **kwargs):
        self.person_type = PersonType.STUDENT
        self.status = MahasiswaStatus.LULUS
        super().save(*args, **kwargs)


# ============================================================================
# MITRA (COLLABORATION PARTNERS)
# ============================================================================

class Mitra(BuktiKegiatanMixin):
    """
    Model untuk menyimpan data mitra/institusi kolaborasi.
    Dapat digunakan sebagai referensi untuk kegiatan (penelitian, pengabdian, kerjasama).
    """

    nama_mitra = models.CharField(max_length=255, unique=True)
    jenis_mitra = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Tipe mitra: Perguruan Tinggi, Industri, Lembaga Pemerintah, NGO, dll"
    )
    alamat = models.TextField(blank=True, null=True)
    kota = models.CharField(max_length=100, blank=True, null=True)
    provinsi = models.CharField(max_length=100, blank=True, null=True)
    negara = models.CharField(max_length=100, blank=True, null=True, default='Indonesia')

    # Kontak
    contact_person = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    website = models.URLField(max_length=500, blank=True, null=True)

    # Informasi Tambahan
    deskripsi = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'mitra'
        verbose_name = 'Mitra'
        verbose_name_plural = 'Mitra'
        ordering = ['nama_mitra']
        indexes = [
            models.Index(fields=['nama_mitra']),
            models.Index(fields=['jenis_mitra']),
            models.Index(fields=['negara']),
        ]

    def __str__(self):
        return f"{self.nama_mitra} ({self.jenis_mitra or 'Umum'})"
