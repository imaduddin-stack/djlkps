tambahkan field pada profil faculty ( profil dosen)
Profil Faculty
Bidang Sertifikasi	
Lembaga Penerbit	
SKIP (Sertifikat Kompetensi Insinyur Profesional)	
STRI (Surat Tanda Registrasi Insinyur)

---
cek table research_activities , community_service  kegiatan_penelitian_pkm --> consolidate, intinya table memiliki judul, ketua, anggota, dan sumberdana ( funcingsources )

aktifitas dosen bisa berupa jenis kegiatan penelitian dan pengabdian , dengan field lain kurang lebih sama. --> tambahkan field jenis_kegiatan

berikan nama table kegiatan_dosen
---
scholarly_publications --> merpakan hasil dari aktifitas research atau  pkm ( community service )--> refer ketable kegiatan_dosen

kegiatan_dosen bisa memiliki lebih dari satu publikasi.

research_outputs, publikasi_dosen ,  dan scholarly_publications --> cosolidate, jadikan 1 table
---

table faculty_profile & mahasiswa, alumni--> jadikan 1 base class, 

alumni = mahaiswa dengan  status sudah lulus, automatically

---
outcome_mahasiswa outcome alumn, luaran, outcome_dosen merge & cosolidate 1 tabel. 

---

output_type_v2 --> tidak perlu lagi , konsolidasikan ke enum pada jenis luaran 

--- 
## MULAI SINI New Requirement v2.5
---
tambahkan evidence table : 

field : Judul, Deskripsi, Jenis Dokumen, linkgdrive(url), valid, review_status, 
---
semua row pada semua table memiliki evidence default blank . 1 evidence bisa dipakai di banyak tabel/row . perlu tambahan tabel evidence-keigatan ?
---


    -- Alumni employment
    employment_status employment_status_v2,
    employment_rate NUMERIC(5, 2),
    average_job_waiting_time_months INTEGER,
    job_waiting_time_months SMALLINT,
    job_relevance job_relevance,
    job_relevance_rate NUMERIC(5, 2),
    job_relevance_score NUMERIC(5, 2),

    workplace_type workplace_type,
    workplace_name VARCHAR(255),
    industry VARCHAR(100),
    job_title VARCHAR(255),
    job_level job_level,

    employer_satisfaction_score NUMERIC(3, 2),
    employer_satisfaction_notes TEXT,
    employer_contact_name VARCHAR(255),
    employer_contact_email VARCHAR(255),
    employer_contact_phone VARCHAR(20),

    

    further_study_status VARCHAR(50),
    further_study_institution VARCHAR(255),

    salary_min NUMERIC(15, 2),
    salary_max NUMERIC(15, 2),

    alumni_count INTEGER,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT satisfaction_valid CHECK (employer_satisfaction_score IS NULL OR (employer_satisfaction_score >= 1 AND employer_satisfaction_score <= 5))

    pisahkan sebagai table tracer 
    ---
    tambahkan employer table seabagai referensi pada table alumni bekerja di ...
    ----

    competency_technical NUMERIC(3, 2),
    competency_soft_skills NUMERIC(3, 2),
    competency_english NUMERIC(3, 2),
    competency_overall NUMERIC(3, 2),
    improvement_suggestions TEXT,

    table survey kompetensi 
    ---

    tambah table prestasi :
    tingkat kompetisi
    judul kompetisi
    prestasi ( juara 1, juara 2, juara 3, juara favorit)
    jenis ( akademik, non akademik)

    ---
---

cek profil dosen sudah memenuhi kebutuhan kolom ini : 
No.	Nama Dosen	
NIDN/NIDK/ NUPTK	
Kategori Dosen	
Nama Prodi Tempat Dosen Menyelesaikan Studi dan Bidang Ilmu			
    Sarjana / Sarjana Terapan	
    Magister / Magister Terapan	
    Doktor/ Doktor Terapan					

Bidang Keahlian 	
Perusahaan / Industri	
Kesesuaian dengan Kompetensi Inti PS	
Jabatan Akademik	
Nomor Sertifikat Pendidik Profesional	
Sertifikat  Kompetensi/ Profesi/  Industri	
    Bidang Sertifikasi	
    Lembaga Penerbit	
Sertifikat  Keinsinyuran		
    SKIP (Sertifikat Kompetensi Insinyur Profesional)	
    STRI (Surat Tanda Registrasi Insinyur)	
Mata Kuliah yang Diampu pada PS yang Diakreditasi 	
Kesesuaian Bidang Keahlian dengan Mata Kuliah yang Diampu	Mata Kuliah yang Diampu pada PS Lain
                				

---
Note : 
Mata Kuliah yang Diampu pada PS yang Diakreditasi 	
Kesesuaian Bidang Keahlian dengan Mata Kuliah yang Diampu	Mata Kuliah yang Diampu pada PS Lain
-->dapatdimasukkan sebagai table workload
------------
v2.6
-----------
tambahan tabel 

tabel buku_SPMI
Jenis Dokumen Penjaminan Mutu	(enum : 
Kebijakan SPMI
Pedoman penerapan siklus PPEPP standar pendidikan tinggi dalam SPMI
Standar dan/atau kriteria, norma, acuan mutu penyelenggaraan pendidikan dan pengelolaan perguruan tinggi
Tata cara pendokumentasian implementasi SPMI
)
No Dokumen	
Tanggal Dokumen
---
Dokumen	
Link Dokumen	
Link Laporan Hasil Audit 	
Link Laporan RTM	
Link Dokumen Peningkatan
---
Jenis Dokumen Penjaminan Mutu	enum : 
Penetapan
Pelaksanaan
Evaluasi
Pengendalian
Peningkatan
---



