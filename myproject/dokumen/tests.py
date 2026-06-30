from django.test import TestCase
from django.utils import timezone
from profil.models import Person
from kegiatan.models import KegiatanDosen
from luaran.models import PublikasiDosen
from dokumen.models import Dokumen, JenisDokumen, ReviewStatusDokumen, EvidenceKegiatan

class DokumenModelTest(TestCase):
    def setUp(self):
        # Membuat data awal untuk testing
        self.person = Person.objects.create(
            name="Dr. Budi Santoso",
            nip="198001012010121001",
            nidn="0601018001"
        )
        
        self.kegiatan = KegiatanDosen.objects.create(
            judul="Penelitian Pengembangan IoT untuk Smart City"
        )
        
        self.publikasi = PublikasiDosen.objects.create(
            judul="Implementasi Smart Sensor pada Smart City"
        )
        
        self.dokumen = Dokumen.objects.create(
            judul="Laporan Kemajuan Penelitian Smart City",
            nama_file="laporan_kemajuan_iot.pdf",
            deskripsi="Laporan kemajuan penelitian IoT bulan ke-6",
            jenis_dokumen=JenisDokumen.LAPORAN,
            link_gdrive="https://drive.google.com/file/d/12345/view",
            file_size=1048576,
            mime_type="application/pdf",
            created_by=self.person
        )

    def test_dokumen_creation(self):
        self.assertEqual(self.dokumen.judul, "Laporan Kemajuan Penelitian Smart City")
        self.assertEqual(self.dokumen.nama_file, "laporan_kemajuan_iot.pdf")
        self.assertEqual(self.dokumen.jenis_dokumen, JenisDokumen.LAPORAN)
        self.assertEqual(self.dokumen.link_gdrive, "https://drive.google.com/file/d/12345/view")
        self.assertTrue(self.dokumen.is_valid)
        self.assertEqual(self.dokumen.review_status, ReviewStatusDokumen.DRAFT)

    def test_attach_document_mixin(self):
        # Menguji method attach_document dari BuktiKegiatanMixin
        self.kegiatan.attach_document(self.dokumen, deskripsi_link="Laporan kemajuan resmi")
        
        # Memastikan relasi Many-to-Many terbentuk dengan benar
        self.assertEqual(self.kegiatan.get_documents().count(), 1)
        self.assertEqual(self.kegiatan.get_documents().first(), self.dokumen)
        
        # Memastikan relasi Many-to-Many dari sisi Dokumen juga bekerja
        self.assertEqual(self.dokumen.kegiatan_dosen_list.count(), 1)
        self.assertEqual(self.dokumen.kegiatan_dosen_list.first(), self.kegiatan)

        # Menguji method detach_document dari BuktiKegiatanMixin
        self.kegiatan.detach_document(self.dokumen)
        self.assertEqual(self.kegiatan.get_documents().count(), 0)
        self.assertEqual(self.dokumen.kegiatan_dosen_list.count(), 0)
