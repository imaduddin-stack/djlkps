from django.db import models

class JenisDokumen(models.TextChoices):
    SURAT_KETERANGAN = 'Surat Keterangan', 'Surat Keterangan'
    SERTIFIKAT = 'Sertifikat', 'Sertifikat'
    LAPORAN = 'Laporan', 'Laporan'
    PUBLIKASI = 'Publikasi', 'Publikasi'
    HKI_PATENT = 'HKI/Patent', 'HKI/Patent'
    IJAZAH = 'Ijazah', 'Ijazah'
    TRANSKRIP = 'Transkrip', 'Transkrip'
    BUKTI_KEHADIRAN = 'Bukti Kehadiran', 'Bukti Kehadiran'
    DOKUMENTASI_KEGIATAN = 'Dokumentasi Kegiatan', 'Dokumentasi Kegiatan'
    KONTRAK_KERJASAMA = 'Kontrak Kerjasama', 'Kontrak Kerjasama'
    HASIL_SURVEY = 'Hasil Survey', 'Hasil Survey'
    LAINNYA = 'Lainnya', 'Lainnya'

class ReviewStatusDokumen(models.TextChoices):
    DRAFT = 'Draft', 'Draft'
    PENDING_REVIEW = 'Pending Review', 'Pending Review'
    APPROVED = 'Approved', 'Approved'
    REJECTED = 'Rejected', 'Rejected'
    ARCHIVED = 'Archived', 'Archived'

class Dokumen(models.Model):
    judul = models.CharField(max_length=500)
    nama_file = models.CharField(max_length=255, blank=True, null=True) # Sesuai request untuk field nama file
    deskripsi = models.TextField(blank=True, null=True)
    jenis_dokumen = models.CharField(
        max_length=50,
        choices=JenisDokumen.choices,
        default=JenisDokumen.LAINNYA
    )
    link_gdrive = models.URLField(max_length=500, blank=True, null=True)
    file_size = models.IntegerField(blank=True, null=True)
    mime_type = models.CharField(max_length=100, blank=True, null=True)
    
    is_valid = models.BooleanField(default=True)
    review_status = models.CharField(
        max_length=50,
        choices=ReviewStatusDokumen.choices,
        default=ReviewStatusDokumen.DRAFT
    )
    
    # Hubungan ke Person di app 'profil'
    reviewed_by = models.ForeignKey(
        'profil.Person',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reviewed_documents'
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    review_notes = models.TextField(blank=True, null=True)
    
    expired_at = models.DateField(null=True, blank=True)
    
    created_by = models.ForeignKey(
        'profil.Person',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_documents'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Many-to-Many fields untuk menghubungkan dokumen dengan kegiatan/entitas lain
    kegiatan_dosen_list = models.ManyToManyField(
        'kegiatan.KegiatanDosen',
        through='EvidenceKegiatan',
        related_name='dokumen'
    )
    publikasi_dosen_list = models.ManyToManyField(
        'luaran.PublikasiDosen',
        through='EvidencePublikasi',
        related_name='dokumen'
    )
    kerjasama_list = models.ManyToManyField(
        'kegiatan.Kerjasama',
        through='EvidenceKerjasama',
        related_name='dokumen'
    )
    person_list = models.ManyToManyField(
        'profil.Person',
        through='EvidencePerson',
        related_name='dokumen'
    )

    class Meta:
        db_table = 'evidence'
        verbose_name = 'Dokumen'
        verbose_name_plural = 'Dokumen'

    def __str__(self):
        return f"{self.judul} ({self.jenis_dokumen})"


# --- Junction Models / Tables (Tabel Penghubung) ---

class EvidenceKegiatan(models.Model):
    evidence = models.ForeignKey(Dokumen, on_delete=models.CASCADE)
    kegiatan_dosen = models.ForeignKey('kegiatan.KegiatanDosen', on_delete=models.CASCADE)
    deskripsi_link = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'evidence_kegiatan'
        unique_together = ('evidence', 'kegiatan_dosen')
        verbose_name = 'Evidence Kegiatan'
        verbose_name_plural = 'Evidence Kegiatan'


class EvidencePublikasi(models.Model):
    evidence = models.ForeignKey(Dokumen, on_delete=models.CASCADE)
    publikasi_dosen = models.ForeignKey('luaran.PublikasiDosen', on_delete=models.CASCADE)
    deskripsi_link = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'evidence_publikasi'
        unique_together = ('evidence', 'publikasi_dosen')
        verbose_name = 'Evidence Publikasi'
        verbose_name_plural = 'Evidence Publikasi'


class EvidenceKerjasama(models.Model):
    evidence = models.ForeignKey(Dokumen, on_delete=models.CASCADE)
    kerjasama = models.ForeignKey('kegiatan.Kerjasama', on_delete=models.CASCADE)
    deskripsi_link = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'evidence_kerjasama'
        unique_together = ('evidence', 'kerjasama')
        verbose_name = 'Evidence Kerjasama'
        verbose_name_plural = 'Evidence Kerjasama'


class EvidencePerson(models.Model):
    evidence = models.ForeignKey(Dokumen, on_delete=models.CASCADE)
    person = models.ForeignKey('profil.Person', on_delete=models.CASCADE)
    deskripsi_link = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'evidence_person'
        unique_together = ('evidence', 'person')
        verbose_name = 'Evidence Person'
        verbose_name_plural = 'Evidence Person'


# --- Abstract Base Model / Mixin untuk digunakan di App lain ---

class BuktiKegiatanMixin(models.Model):
    """
    Abstract base model yang dapat diwarisi (inherited) oleh model di app lain
    (seperti KegiatanDosen, PublikasiDosen, Kerjasama, Person) agar dapat dengan
    mudah mengelola dokumen bukti kegiatan (evidence).
    """
    class Meta:
        abstract = True

    def attach_document(self, dokumen, deskripsi_link=""):
        """
        Menghubungkan Dokumen (Evidence) ke instance model ini.
        """
        model_name = self.__class__.__name__
        if model_name == 'KegiatanDosen':
            return EvidenceKegiatan.objects.get_or_create(
                evidence=dokumen,
                kegiatan_dosen=self,
                defaults={'deskripsi_link': deskripsi_link}
            )[0]
        elif model_name == 'PublikasiDosen':
            return EvidencePublikasi.objects.get_or_create(
                evidence=dokumen,
                publikasi_dosen=self,
                defaults={'deskripsi_link': deskripsi_link}
            )[0]
        elif model_name == 'Kerjasama':
            return EvidenceKerjasama.objects.get_or_create(
                evidence=dokumen,
                kerjasama=self,
                defaults={'deskripsi_link': deskripsi_link}
            )[0]
        elif model_name == 'Person':
            return EvidencePerson.objects.get_or_create(
                evidence=dokumen,
                person=self,
                defaults={'deskripsi_link': deskripsi_link}
            )[0]
        raise NotImplementedError(f"attach_document() belum diimplementasikan untuk model {model_name}")

    def detach_document(self, dokumen):
        """
        Memutuskan hubungan Dokumen (Evidence) dari instance model ini.
        """
        model_name = self.__class__.__name__
        if model_name == 'KegiatanDosen':
            EvidenceKegiatan.objects.filter(evidence=dokumen, kegiatan_dosen=self).delete()
        elif model_name == 'PublikasiDosen':
            EvidencePublikasi.objects.filter(evidence=dokumen, publikasi_dosen=self).delete()
        elif model_name == 'Kerjasama':
            EvidenceKerjasama.objects.filter(evidence=dokumen, kerjasama=self).delete()
        elif model_name == 'Person':
            EvidencePerson.objects.filter(evidence=dokumen, person=self).delete()
        else:
            raise NotImplementedError(f"detach_document() belum diimplementasikan untuk model {model_name}")

    def get_documents(self):
        """
        Mengambil semua Dokumen (Evidence) yang terhubung ke instance model ini.
        """
        return self.dokumen.all()
