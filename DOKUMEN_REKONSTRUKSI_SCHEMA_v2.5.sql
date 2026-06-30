-- ============================================================================
-- LKPS v2.5 - REKONSTRUKSI SCHEMA FINAL
-- Berdasarkan perubahanfield.md (Updated dengan requirement v2.5)
--
-- Perubahan Utama v2.5:
-- 1. Faculty Profile: Lengkapi field (NIDN/NIDK/NUPTK, Kategori, Pendidikan, Keahlian, dll)
-- 2. Evidence Table: Untuk semua dokumen/bukti di aplikasi
-- 3. Evidence-Entity Junction Tables: Link evidence ke berbagai tabel
-- 4. Tracer Study Table: Pisah dari outcomes (alumni employment tracking)
-- 5. Employer Table: Master data tempat kerja alumni
-- 6. Kompetency Survey Table: Pisah dari outcomes (assessment kompetensi)
-- 7. Prestasi Table: Track prestasi mahasiswa/alumni
-- 8. Remove: output_type_v2 ENUM (consolidate ke publication_type_v2)
-- ============================================================================

-- =============== ENUM TYPES DEFINITION ===============

-- =============== INSTITUTIONAL ===============
CREATE TYPE vmts_type AS ENUM (
    'Visi PT', 'Misi PT', 'Visi UPPS', 'Visi PS', 'Strategi PS'
);

CREATE TYPE ps_status AS ENUM (
    'Akreditasi', 'Sertifikasi', 'Evaluasi Diri'
);

-- =============== PERSON TYPE ===============
CREATE TYPE person_type AS ENUM (
    'Faculty',
    'Student'
);

-- =============== FACULTY CATEGORY ===============
CREATE TYPE kategori_dosen AS ENUM (
    'Dosen Tetap',
    'Dosen Tidak Tetap',
    'Dosen Luar Biasa'
);

-- =============== EDUCATION LEVEL ===============
CREATE TYPE tingkat_pendidikan AS ENUM (
    'Sarjana',
    'Sarjana Terapan',
    'Magister',
    'Magister Terapan',
    'Doktor',
    'Doktor Terapan'
);

-- =============== COLLABORATION ===============
CREATE TYPE jenis_kerjasama AS ENUM (
    'Pendidikan', 'Penelitian', 'Pengabdian'
);

CREATE TYPE tingkat_kerjasama AS ENUM (
    'Internasional', 'Nasional', 'Lokal/Wilayah'
);

CREATE TYPE status_kerjasama AS ENUM (
    'Aktif', 'Tidak Aktif', 'Habis Masa Berlaku'
);

CREATE TYPE funding_source_v2 AS ENUM (
    'Perguruan Tinggi/Mandiri',
    'Lembaga Dalam Negeri (di luar PT)',
    'Lembaga Luar Negeri'
);

-- =============== CURRICULUM ===============
CREATE TYPE jenis_matakuliah AS ENUM (
    'Matakuliah Basic Science',
    'Matakuliah Kompetensi',
    'Matakuliah Umum',
    'Matakuliah Dasar Keahlian'
);

-- =============== FACULTY CERTIFICATION ===============
CREATE TYPE sertifikasi_insinyur AS ENUM (
    'SKIP', -- Sertifikat Kompetensi Insinyur Profesional
    'STRI'  -- Surat Tanda Registrasi Insinyur
);

-- =============== KEGIATAN DOSEN (ACTIVITY TYPE) ===============
CREATE TYPE jenis_kegiatan_dosen AS ENUM (
    'Penelitian Dasar',
    'Penelitian Terapan',
    'Penelitian Pengembangan',
    'PkM - Training',
    'PkM - Konsultasi',
    'PkM - Pengembangan Masyarakat',
    'PkM - Pelatihan Teknis',
    'PkM - Pemberdayaan Ekonomi'
);

-- =============== PUBLIKASI & LUARAN (CONSOLIDATED) ===============
CREATE TYPE publication_type_v2 AS ENUM (
    -- Publikasi Jurnal/Prosiding
    'Jurnal Nasional Tidak Terakreditasi',
    'Jurnal Nasional Terakreditasi',
    'Jurnal Internasional',
    'Jurnal Internasional Bereputasi',
    'Prosiding Nasional/Wilayah',
    'Prosiding Internasional Tidak Terindeks',
    'Prosiding Scopus/WoS Internasional',
    -- HKI & Luaran
    'HKI-Paten',
    'HKI-Paten Sederhana',
    'HKI-Hakcipta Design',
    'Teknologi Tepat Guna',
    'Buku ISBN',
    'Book Chapter'
);

CREATE TYPE sinta_rank AS ENUM (
    '1', '2', '3', '4', '5', '6'
);

CREATE TYPE research_type AS ENUM (
    'Basic', 'Applied', 'Development'
);

CREATE TYPE research_output_status AS ENUM (
    'Submitted', 'Approved', 'Published', 'Commercialized'
);

-- =============== EVIDENCE/DOKUMEN TYPE ===============
CREATE TYPE jenis_dokumen AS ENUM (
    'Surat Keterangan',
    'Sertifikat',
    'Laporan',
    'Publikasi',
    'HKI/Patent',
    'Ijazah',
    'Transkrip',
    'Bukti Kehadiran',
    'Dokumentasi Kegiatan',
    'Kontrak Kerjasama',
    'Hasil Survey',
    'Lainnya'
);

CREATE TYPE review_status_dokumen AS ENUM (
    'Draft',
    'Pending Review',
    'Approved',
    'Rejected',
    'Archived'
);

-- =============== SUPPORT STAFF ===============
CREATE TYPE support_staff_position AS ENUM (
    'Laboran', 'Teknisi', 'Administrasi'
);

-- =============== QUALITY ASSURANCE ===============
CREATE TYPE checklist_status AS ENUM (
    'Completed', 'In Progress', 'Pending'
);

CREATE TYPE accreditation_category AS ENUM (
    'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7'
);

-- =============== SERVICE ===============
CREATE TYPE service_type AS ENUM (
    'Training', 'Consultation', 'Community Development'
);

-- =============== STUDENT & ALUMNI ===============
CREATE TYPE mahasiswa_status AS ENUM (
    'Aktif', 'Lulus', 'Keluar', 'Undur'
);

CREATE TYPE jenis_pendaftaran AS ENUM (
    'Regular', 'Asing', 'Alih Kredit'
);

CREATE TYPE employment_status_v2 AS ENUM (
    'Employed', 'Self-Employed', 'Entrepreneur', 'Unemployed', 'Further Study'
);

CREATE TYPE workplace_type AS ENUM (
    'Private Company', 'Government', 'NGO', 'Self-Employed', 'Education', 'Other'
);

CREATE TYPE job_relevance AS ENUM (
    'Sangat Relevan', 'Relevan', 'Kurang Relevan', 'Tidak Relevan'
);

CREATE TYPE job_level AS ENUM (
    'Entry Level', 'Supervisor', 'Manager', 'Director', 'Executive', 'Other'
);

-- =============== PRESTASI TYPE ===============
CREATE TYPE tingkat_kompetisi AS ENUM (
    'Internasional',
    'Nasional',
    'Regional',
    'Lokal/Universitas'
);

CREATE TYPE jenis_prestasi AS ENUM (
    'Akademik',
    'Non-Akademik'
);

CREATE TYPE kategori_prestasi AS ENUM (
    'Juara 1',
    'Juara 2',
    'Juara 3',
    'Juara Favorit',
    'Peserta',
    'Lainnya'
);

-- ============================================================================
-- CORE TABLES
-- ============================================================================

### 1. program_studi
CREATE TABLE program_studi (
    id SERIAL PRIMARY KEY,
    nama_ps VARCHAR(255) NOT NULL UNIQUE,
    status_peringkat ps_status NOT NULL,
    sk_number VARCHAR(100),
    sk_date DATE,
    expiry_date DATE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT sk_date_valid CHECK (sk_date <= expiry_date)
);
CREATE INDEX idx_program_studi_status ON program_studi(status_peringkat);

### 2. vmts
CREATE TABLE vmts (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    vmts_type vmts_type NOT NULL,
    statement TEXT NOT NULL,
    sk_number VARCHAR(100),
    document_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_vmts_ps_type ON vmts(program_studi_id, vmts_type);

### 3. kerjasama
CREATE TABLE kerjasama (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    nama_mitra VARCHAR(255) NOT NULL,
    jenis_kerjasama jenis_kerjasama NOT NULL,
    tingkat_kerjasama tingkat_kerjasama NOT NULL,
    judul_kegiatan VARCHAR(500) NOT NULL,
    manfaat_bagi_ps TEXT,
    tgl_mulai DATE NOT NULL,
    tgl_akhir DATE,
    duration_years NUMERIC(5, 2),
    status status_kerjasama NOT NULL DEFAULT 'Aktif',
    evidence_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT end_date_valid CHECK (tgl_akhir IS NULL OR tgl_akhir >= tgl_mulai)
);
CREATE INDEX idx_kerjasama_ps ON kerjasama(program_studi_id);
CREATE INDEX idx_kerjasama_type_status ON kerjasama(jenis_kerjasama, status);

### 4. sumber_dana
CREATE TABLE sumber_dana (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    funding_type VARCHAR(255) NOT NULL,
    allocation_amount NUMERIC(15, 2),
    usage_description TEXT,
    fiscal_year INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_sumber_dana_ps ON sumber_dana(program_studi_id);

### 5. curriculum
CREATE TABLE curriculum (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    curriculum_year INTEGER NOT NULL,
    total_sks INTEGER NOT NULL,
    description TEXT,
    document_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(program_studi_id, curriculum_year)
);
CREATE INDEX idx_curriculum_ps_year ON curriculum(program_studi_id, curriculum_year);

### 6. courses
CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    curriculum_id INTEGER NOT NULL REFERENCES curriculum(id),
    course_code VARCHAR(50) NOT NULL,
    course_title VARCHAR(255) NOT NULL,
    credit_hours INTEGER NOT NULL,
    semester INTEGER,
    jenis_matakuliah jenis_matakuliah NOT NULL DEFAULT 'Matakuliah Umum',
    documentation_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(curriculum_id, course_code)
);
CREATE INDEX idx_courses_curriculum ON courses(curriculum_id);
CREATE INDEX idx_courses_jenis_matakuliah ON courses(jenis_matakuliah);

### 7. course_integration
CREATE TABLE course_integration (
    id SERIAL PRIMARY KEY,
    course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    integration_type VARCHAR(50) NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_course_integration_course ON course_integration(course_id);

### 8. capstone_design
CREATE TABLE capstone_design (
    id SERIAL PRIMARY KEY,
    curriculum_id INTEGER NOT NULL REFERENCES curriculum(id),
    course_code VARCHAR(50) NOT NULL,
    course_title VARCHAR(255) NOT NULL,
    semester INTEGER NOT NULL,
    sks INTEGER NOT NULL,
    assessment_method TEXT,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_capstone_curriculum ON capstone_design(curriculum_id);

### 9. persons (CONSOLIDATED: faculty + mahasiswa + alumni)
CREATE TABLE persons (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER REFERENCES program_studi(id) ON DELETE SET NULL,
    person_type person_type NOT NULL,

    -- ═══ DATA UMUM ═══
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE,
    phone VARCHAR(20),
    address TEXT,
    city VARCHAR(100),
    province VARCHAR(100),

    -- ═══ FACULTY-SPECIFIC ═══
    nip VARCHAR(50) UNIQUE,
    nidn VARCHAR(50) UNIQUE,  -- NEW: NIDN (Nomor Identitas Dosen Nasional)
    nidk VARCHAR(50) UNIQUE,  -- NEW: NIDK (untuk dosen non-PNS)
    nuptk VARCHAR(50) UNIQUE, -- NEW: NUPTK (untuk karyawan)
    kategori_dosen kategori_dosen, -- NEW: Dosen Tetap/Tidak Tetap/Luar Biasa
    academic_position VARCHAR(100),
    education_background TEXT,
    qualification_summary TEXT,
    research_interests TEXT,

    -- ═══ PENDIDIKAN FORMAL (NEW) ═══
    -- Struktur: program_studi_name | bidang_ilmu | tingkat_pendidikan
    pendidikan_s1_prodi VARCHAR(255),
    pendidikan_s1_bidang VARCHAR(255),
    pendidikan_s1_universitas VARCHAR(255),
    pendidikan_s2_prodi VARCHAR(255),
    pendidikan_s2_bidang VARCHAR(255),
    pendidikan_s2_universitas VARCHAR(255),
    pendidikan_s3_prodi VARCHAR(255),
    pendidikan_s3_bidang VARCHAR(255),
    pendidikan_s3_universitas VARCHAR(255),

    -- ═══ BIDANG KEAHLIAN & INDUSTRI (NEW) ═══
    bidang_keahlian VARCHAR(500),
    perusahaan_industri VARCHAR(255),
    kesesuaian_kompetensi_inti_ps TEXT,

    -- ═══ SERTIFIKAT PENDIDIK PROFESIONAL (NEW) ═══
    nomor_sertifikat_pendidik VARCHAR(100),
    tanggal_sertifikat_pendidik DATE,

    -- ═══ SERTIFIKASI KOMPETENSI/PROFESI/INDUSTRI ═══
    bidang_sertifikasi_kompetensi VARCHAR(255),
    lembaga_penerbit_sertifikasi_kompetensi VARCHAR(255),
    nomor_sertifikasi_kompetensi VARCHAR(100),
    tanggal_sertifikasi_kompetensi DATE,

    -- ═══ SERTIFIKAT KEINSINYURAN ═══
    sertifikasi_insinyur sertifikasi_insinyur,
    nomor_sertifikasi_insinyur VARCHAR(100),
    tanggal_sertifikasi_insinyur DATE,
    tanggal_expired_sertifikasi_insinyur DATE,

    -- ═══ STUDENT-SPECIFIC ═══
    nim VARCHAR(20) UNIQUE,
    status mahasiswa_status DEFAULT 'Aktif',
    jenis_pendaftaran jenis_pendaftaran,
    angkatan SMALLINT,
    tgl_masuk DATE,
    tgl_lulus DATE,
    ipk NUMERIC(3, 2),
    total_credits_completed SMALLINT DEFAULT 0,
    total_credits_required SMALLINT DEFAULT 144,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT ipk_valid CHECK (ipk IS NULL OR (ipk >= 0 AND ipk <= 4.0)),
    CONSTRAINT tgl_lulus_after_masuk CHECK (tgl_lulus IS NULL OR tgl_lulus >= tgl_masuk),
    CONSTRAINT person_type_valid CHECK (
        (person_type = 'Faculty' AND nip IS NOT NULL) OR
        (person_type = 'Student' AND nim IS NOT NULL)
    )
);
CREATE INDEX idx_persons_ps ON persons(program_studi_id);
CREATE INDEX idx_persons_type ON persons(person_type);
CREATE INDEX idx_persons_nip ON persons(nip);
CREATE INDEX idx_persons_nidn ON persons(nidn);
CREATE INDEX idx_persons_nim ON persons(nim);
CREATE INDEX idx_persons_status ON persons(status);
CREATE INDEX idx_persons_angkatan ON persons(angkatan);
CREATE INDEX idx_persons_tgl_lulus ON persons(tgl_lulus);

### 10. faculty_workload
CREATE TABLE faculty_workload (
    id SERIAL PRIMARY KEY,
    faculty_id INTEGER NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    academic_year VARCHAR(9) NOT NULL,
    teaching_load_hours INTEGER,
    research_hours INTEGER,
    service_hours INTEGER,
    total_hours INTEGER GENERATED ALWAYS AS (
        COALESCE(teaching_load_hours, 0) + COALESCE(research_hours, 0) + COALESCE(service_hours, 0)
    ) STORED,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(faculty_id, academic_year)
);
CREATE INDEX idx_faculty_workload_faculty_year ON faculty_workload(faculty_id, academic_year);

### 11. faculty_teaching_courses
-- NEW: Track mata kuliah yang diampu per dosen per PS
CREATE TABLE faculty_teaching_courses (
    id SERIAL PRIMARY KEY,
    faculty_id INTEGER NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    academic_year VARCHAR(9) NOT NULL,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),

    kesesuaian_bidang_keahlian NUMERIC(3, 2),  -- % kesesuaian
    is_core_course BOOLEAN DEFAULT TRUE,
    teaching_at_other_ps TEXT,  -- JSON array: PS lain tempat dosen mengajar MK ini

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(faculty_id, course_id, academic_year, program_studi_id)
);
CREATE INDEX idx_faculty_teaching_faculty ON faculty_teaching_courses(faculty_id);
CREATE INDEX idx_faculty_teaching_course ON faculty_teaching_courses(course_id);
CREATE INDEX idx_faculty_teaching_year ON faculty_teaching_courses(academic_year);

### 12. support_staff
CREATE TABLE support_staff (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER REFERENCES program_studi(id) ON DELETE SET NULL,
    name VARCHAR(255) NOT NULL,
    position support_staff_position NOT NULL,
    department VARCHAR(100),
    qualifications TEXT,
    responsibilities TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_support_staff_ps ON support_staff(program_studi_id);

### 13. kegiatan_dosen (research + community service consolidated)
CREATE TABLE kegiatan_dosen (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    ketua_dosen_id INTEGER NOT NULL REFERENCES persons(id),

    judul VARCHAR(500) NOT NULL,
    jenis_kegiatan jenis_kegiatan_dosen NOT NULL,
    description TEXT,

    tahun_akademik VARCHAR(9),
    tahun_penelitian SMALLINT,
    start_date DATE NOT NULL,
    end_date DATE,

    funding_source funding_source_v2 NOT NULL,
    amount_budget NUMERIC(15, 2),

    anggota_dosen TEXT,  -- JSON array of faculty IDs
    student_count INTEGER DEFAULT 0,
    mahasiswa_list TEXT,  -- JSON array

    partner_institution VARCHAR(255),
    beneficiary_count INTEGER,
    outcome_summary TEXT,

    status VARCHAR(50),
    evidence_link VARCHAR(500),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT end_date_valid CHECK (end_date IS NULL OR end_date >= start_date),
    CONSTRAINT tahun_penelitian_check CHECK (tahun_penelitian IS NULL OR (tahun_penelitian >= 1 AND tahun_penelitian <= 3))
);
CREATE INDEX idx_kegiatan_ps ON kegiatan_dosen(program_studi_id);
CREATE INDEX idx_kegiatan_ketua ON kegiatan_dosen(ketua_dosen_id);
CREATE INDEX idx_kegiatan_jenis ON kegiatan_dosen(jenis_kegiatan);

### 14. publikasi_dosen (publikasi + luaran consolidated)
CREATE TABLE publikasi_dosen (
    id SERIAL PRIMARY KEY,
    kegiatan_dosen_id INTEGER NOT NULL REFERENCES kegiatan_dosen(id) ON DELETE CASCADE,
    author_dosen_id INTEGER NOT NULL REFERENCES persons(id),

    judul VARCHAR(500) NOT NULL,
    jenis publication_type_v2 NOT NULL,
    tahun_publikasi INTEGER NOT NULL,
    tahun_akademik VARCHAR(9),

    nama_jurnal_konferensi VARCHAR(500),
    volume_issue VARCHAR(50),
    page_range VARCHAR(50),
    doi VARCHAR(100),
    issn_isbn VARCHAR(50),

    is_scopus BOOLEAN DEFAULT FALSE,
    is_wos BOOLEAN DEFAULT FALSE,
    sinta_rank sinta_rank,
    citation_count INTEGER DEFAULT 0,

    nomor_identitas VARCHAR(100),
    keterangan VARCHAR(500),
    tanggal_perolehan DATE,
    inventor_author TEXT,

    is_commercialized BOOLEAN DEFAULT FALSE,
    commercialization_details TEXT,
    industry_partner VARCHAR(255),
    output_status research_output_status DEFAULT 'Submitted',

    link_bukti VARCHAR(500),
    link_jurnal VARCHAR(500),
    evidence_link VARCHAR(500),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_publikasi_kegiatan ON publikasi_dosen(kegiatan_dosen_id);
CREATE INDEX idx_publikasi_author ON publikasi_dosen(author_dosen_id);
CREATE INDEX idx_publikasi_jenis ON publikasi_dosen(jenis);
CREATE INDEX idx_publikasi_tahun ON publikasi_dosen(tahun_publikasi);

### 15. outcomes (student cohort outcomes)
CREATE TABLE outcomes (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    academic_year VARCHAR(9),
    graduation_year SMALLINT,

    enrollment_count_domestic INTEGER,
    enrollment_count_international INTEGER,
    graduation_count INTEGER,
    average_gpa NUMERIC(3, 2),
    study_duration_average NUMERIC(4, 2),
    graduation_achievement_rate NUMERIC(5, 2),

    employment_rate NUMERIC(5, 2),
    average_job_waiting_time_months INTEGER,
    job_relevance_rate NUMERIC(5, 2),
    employer_satisfaction_score NUMERIC(3, 2),

    alumni_count INTEGER,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_outcomes_ps_year ON outcomes(program_studi_id, graduation_year);

### 16. employer (NEW: Master data perusahaan/tempat kerja)
CREATE TABLE employer (
    id SERIAL PRIMARY KEY,
    nama_perusahaan VARCHAR(255) NOT NULL UNIQUE,
    industry VARCHAR(100),
    jenis_perusahaan VARCHAR(100),
    alamat TEXT,
    kota VARCHAR(100),
    provinsi VARCHAR(100),
    website VARCHAR(255),
    contact_person VARCHAR(255),
    email_contact VARCHAR(255),
    phone_contact VARCHAR(20),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_employer_nama ON employer(nama_perusahaan);
CREATE INDEX idx_employer_industry ON employer(industry);

### 17. tracer_study (NEW: Pisah dari outcomes untuk alumni employment tracking)
CREATE TABLE tracer_study (
    id SERIAL PRIMARY KEY,
    mahasiswa_id INTEGER NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    employer_id INTEGER REFERENCES employer(id) ON DELETE SET NULL,

    graduation_year SMALLINT NOT NULL,
    survey_date DATE,
    survey_method VARCHAR(50),

    employment_status employment_status_v2 NOT NULL,
    job_title VARCHAR(255),
    job_level job_level,
    job_waiting_time_months SMALLINT,
    job_relevance job_relevance,
    job_relevance_score NUMERIC(5, 2),

    workplace_type workplace_type,
    workplace_name VARCHAR(255),  -- fallback jika tidak ada employer_id
    industry VARCHAR(100),

    employer_satisfaction_score NUMERIC(3, 2),
    employer_satisfaction_notes TEXT,
    employer_contact_name VARCHAR(255),
    employer_contact_email VARCHAR(255),
    employer_contact_phone VARCHAR(20),

    salary_min NUMERIC(15, 2),
    salary_max NUMERIC(15, 2),

    further_study_status VARCHAR(50),
    further_study_institution VARCHAR(255),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT satisfaction_valid CHECK (employer_satisfaction_score IS NULL OR (employer_satisfaction_score >= 1 AND employer_satisfaction_score <= 5)),
    CONSTRAINT waiting_time_positive CHECK (job_waiting_time_months IS NULL OR job_waiting_time_months >= 0),
    UNIQUE(mahasiswa_id, graduation_year)
);
CREATE INDEX idx_tracer_mahasiswa ON tracer_study(mahasiswa_id);
CREATE INDEX idx_tracer_employer ON tracer_study(employer_id);
CREATE INDEX idx_tracer_grad_year ON tracer_study(graduation_year);
CREATE INDEX idx_tracer_employment ON tracer_study(employment_status);

### 18. kompetency_survey (NEW: Pisah dari outcomes untuk competency assessment)
CREATE TABLE kompetency_survey (
    id SERIAL PRIMARY KEY,
    mahasiswa_id INTEGER NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    tracer_study_id INTEGER REFERENCES tracer_study(id) ON DELETE SET NULL,

    survey_date DATE,
    survey_method VARCHAR(50),

    competency_technical NUMERIC(3, 2),
    competency_soft_skills NUMERIC(3, 2),
    competency_english NUMERIC(3, 2),
    competency_overall NUMERIC(3, 2),

    improvement_suggestions TEXT,
    surveyee_name VARCHAR(255),
    surveyee_role VARCHAR(100),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_kompetency_mahasiswa ON kompetency_survey(mahasiswa_id);
CREATE INDEX idx_kompetency_tracer ON kompetency_survey(tracer_study_id);

### 19. prestasi (NEW: Track prestasi mahasiswa/alumni)
CREATE TABLE prestasi (
    id SERIAL PRIMARY KEY,
    mahasiswa_id INTEGER NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    program_studi_id INTEGER REFERENCES program_studi(id) ON DELETE SET NULL,

    judul_kompetisi VARCHAR(500) NOT NULL,
    jenis_prestasi jenis_prestasi NOT NULL,
    tingkat_kompetisi tingkat_kompetisi NOT NULL,
    kategori_prestasi kategori_prestasi NOT NULL,

    tanggal_kompetisi DATE,
    tempat_kompetisi VARCHAR(255),
    penyelenggara VARCHAR(255),

    hadiah_uang NUMERIC(15, 2),
    sertifikat_link VARCHAR(500),
    bukti_lainnya TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_prestasi_mahasiswa ON prestasi(mahasiswa_id);
CREATE INDEX idx_prestasi_jenis ON prestasi(jenis_prestasi);
CREATE INDEX idx_prestasi_tingkat ON prestasi(tingkat_kompetisi);

### 20. accreditation_checklist
CREATE TABLE accreditation_checklist (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    category_code accreditation_category NOT NULL,
    item_number INTEGER NOT NULL,
    item_description TEXT NOT NULL,
    completion_status checklist_status NOT NULL DEFAULT 'Pending',
    evidence_notes TEXT,
    evidence_link VARCHAR(500),
    last_verified_date DATE,
    verification_authority VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(program_studi_id, category_code, item_number)
);
CREATE INDEX idx_accreditation_checklist_ps ON accreditation_checklist(program_studi_id);

-- ============================================================================
-- EVIDENCE/DOKUMEN MANAGEMENT SYSTEM (NEW - v2.5)
-- ============================================================================

### 21. evidence (Master table untuk semua bukti/dokumen)
CREATE TABLE evidence (
    id SERIAL PRIMARY KEY,
    judul VARCHAR(500) NOT NULL,
    deskripsi TEXT,
    jenis_dokumen jenis_dokumen NOT NULL,
    link_gdrive VARCHAR(500),  -- URL ke Google Drive / Cloud storage
    file_size INTEGER,  -- size in bytes
    mime_type VARCHAR(100),

    is_valid BOOLEAN DEFAULT TRUE,
    review_status review_status_dokumen DEFAULT 'Draft',
    reviewed_by INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    reviewed_at TIMESTAMP,
    review_notes TEXT,

    expired_at DATE,  -- optional: tanggal kadaluarsa dokumen

    created_by INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_evidence_jenis ON evidence(jenis_dokumen);
CREATE INDEX idx_evidence_review_status ON evidence(review_status);
CREATE INDEX idx_evidence_valid ON evidence(is_valid);
CREATE INDEX idx_evidence_created_by ON evidence(created_by);

-- ============================================================================
-- JUNCTION TABLES: Evidence linking to various entities
-- ============================================================================

### evidence_kegiatan: Link evidence to activities
CREATE TABLE evidence_kegiatan (
    id SERIAL PRIMARY KEY,
    evidence_id INTEGER NOT NULL REFERENCES evidence(id) ON DELETE CASCADE,
    kegiatan_dosen_id INTEGER NOT NULL REFERENCES kegiatan_dosen(id) ON DELETE CASCADE,
    deskripsi_link TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(evidence_id, kegiatan_dosen_id)
);
CREATE INDEX idx_evidence_kegiatan_evidence ON evidence_kegiatan(evidence_id);
CREATE INDEX idx_evidence_kegiatan_activity ON evidence_kegiatan(kegiatan_dosen_id);

### evidence_publikasi: Link evidence to publications
CREATE TABLE evidence_publikasi (
    id SERIAL PRIMARY KEY,
    evidence_id INTEGER NOT NULL REFERENCES evidence(id) ON DELETE CASCADE,
    publikasi_dosen_id INTEGER NOT NULL REFERENCES publikasi_dosen(id) ON DELETE CASCADE,
    deskripsi_link TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(evidence_id, publikasi_dosen_id)
);
CREATE INDEX idx_evidence_publikasi_evidence ON evidence_publikasi(evidence_id);
CREATE INDEX idx_evidence_publikasi_publication ON evidence_publikasi(publikasi_dosen_id);

### evidence_kerjasama: Link evidence to collaborations
CREATE TABLE evidence_kerjasama (
    id SERIAL PRIMARY KEY,
    evidence_id INTEGER NOT NULL REFERENCES evidence(id) ON DELETE CASCADE,
    kerjasama_id INTEGER NOT NULL REFERENCES kerjasama(id) ON DELETE CASCADE,
    deskripsi_link TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(evidence_id, kerjasama_id)
);
CREATE INDEX idx_evidence_kerjasama_evidence ON evidence_kerjasama(evidence_id);
CREATE INDEX idx_evidence_kerjasama_collaboration ON evidence_kerjasama(kerjasama_id);

### evidence_person: Link evidence to persons (sertifikat, ijazah, etc)
CREATE TABLE evidence_person (
    id SERIAL PRIMARY KEY,
    evidence_id INTEGER NOT NULL REFERENCES evidence(id) ON DELETE CASCADE,
    person_id INTEGER NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    deskripsi_link TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(evidence_id, person_id)
);
CREATE INDEX idx_evidence_person_evidence ON evidence_person(evidence_id);
CREATE INDEX idx_evidence_person_person ON evidence_person(person_id);

-- ============================================================================
-- BACKWARD COMPATIBILITY VIEWS
-- ============================================================================

CREATE VIEW faculty_profiles AS
SELECT
    id, program_studi_id, name, email, phone,
    nip, nidn, nidk, nuptk, kategori_dosen,
    academic_position, education_background, qualification_summary, research_interests,
    bidang_keahlian, perusahaan_industri,
    sertifikasi_insinyur, nomor_sertifikasi_insinyur, tanggal_sertifikasi_insinyur,
    created_at, updated_at
FROM persons
WHERE person_type = 'Faculty'
ORDER BY name;

CREATE VIEW mahasiswa AS
SELECT
    id, program_studi_id, name, email, phone, address, city, province,
    nim, status, jenis_pendaftaran, angkatan, tgl_masuk, tgl_lulus, ipk,
    total_credits_completed, created_at, updated_at
FROM persons
WHERE person_type = 'Student'
ORDER BY angkatan, name;

CREATE VIEW alumni AS
SELECT
    id, program_studi_id, name, email, phone, address, city, province,
    nim, jenis_pendaftaran, angkatan, tgl_masuk, tgl_lulus, ipk,
    total_credits_completed, created_at, updated_at
FROM persons
WHERE person_type = 'Student' AND status = 'Lulus'
ORDER BY tgl_lulus DESC;

CREATE VIEW kegiatan_penelitian AS
SELECT * FROM kegiatan_dosen
WHERE jenis_kegiatan IN ('Penelitian Dasar', 'Penelitian Terapan', 'Penelitian Pengembangan');

CREATE VIEW kegiatan_pkm AS
SELECT * FROM kegiatan_dosen
WHERE jenis_kegiatan LIKE 'PkM%';

CREATE VIEW publikasi AS
SELECT
    p.id, p.kegiatan_dosen_id, k.judul as kegiatan_judul,
    p.author_dosen_id, author.name as author_name,
    p.judul, p.jenis, p.tahun_publikasi,
    p.is_scopus, p.is_wos, p.citation_count, p.output_status,
    p.created_at, p.updated_at
FROM publikasi_dosen p
JOIN kegiatan_dosen k ON p.kegiatan_dosen_id = k.id
JOIN persons author ON p.author_dosen_id = author.id
ORDER BY p.tahun_publikasi DESC;

CREATE VIEW alumni_employment AS
SELECT
    p.id, p.nim, p.name, p.tgl_lulus,
    ts.employment_status, ts.job_title, ts.job_level,
    e.nama_perusahaan as workplace_name, e.industry,
    ts.job_waiting_time_months, ts.job_relevance,
    ts.employer_satisfaction_score,
    ts.salary_min, ts.salary_max,
    ks.competency_overall,
    ts.created_at, ts.updated_at
FROM persons p
LEFT JOIN tracer_study ts ON p.id = ts.mahasiswa_id
LEFT JOIN employer e ON ts.employer_id = e.id
LEFT JOIN kompetency_survey ks ON ts.id = ks.tracer_study_id
WHERE p.person_type = 'Student' AND p.status = 'Lulus'
ORDER BY p.tgl_lulus DESC;

CREATE VIEW prestasi_summary AS
SELECT
    p.id, p.nim, p.name, p.angkatan,
    COUNT(*) as total_prestasi,
    SUM(CASE WHEN pres.kategori_prestasi = 'Juara 1' THEN 1 ELSE 0 END) as juara_1,
    SUM(CASE WHEN pres.kategori_prestasi = 'Juara 2' THEN 1 ELSE 0 END) as juara_2,
    SUM(CASE WHEN pres.kategori_prestasi = 'Juara 3' THEN 1 ELSE 0 END) as juara_3,
    SUM(CASE WHEN pres.jenis_prestasi = 'Akademik' THEN 1 ELSE 0 END) as prestasi_akademik,
    SUM(CASE WHEN pres.jenis_prestasi = 'Non-Akademik' THEN 1 ELSE 0 END) as prestasi_non_akademik
FROM persons p
LEFT JOIN prestasi pres ON p.id = pres.mahasiswa_id
WHERE p.person_type = 'Student'
GROUP BY p.id, p.nim, p.name, p.angkatan
ORDER BY total_prestasi DESC;

-- ============================================================================
-- v2.6 NEW TABLES - SPMI (Sistem Penjaminan Mutu Internal)
-- ============================================================================

-- =============== ADDITIONAL ENUMS FOR v2.6 ===============

CREATE TYPE jenis_dokumen_spmi AS ENUM (
    'Kebijakan SPMI',
    'Pedoman Penerapan Siklus PPEPP Standar Pendidikan Tinggi dalam SPMI',
    'Standar dan Kriteria Norma Acuan Mutu Penyelenggaraan Pendidikan dan Pengelolaan Perguruan Tinggi',
    'Tata Cara Pendokumentasian Implementasi SPMI'
);

CREATE TYPE tahap_siklus_spmi AS ENUM (
    'Penetapan',
    'Pelaksanaan',
    'Evaluasi',
    'Pengendalian',
    'Peningkatan'
);

-- =============== SPMI TABLES ===============

### 26. buku_spmi (SPMI Document Management)
-- Master table untuk semua dokumen penjaminan mutu internal
CREATE TABLE buku_spmi (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),

    -- ═══ DOKUMEN IDENTITAS ═══
    nomor_dokumen VARCHAR(100) NOT NULL,
    tanggal_dokumen DATE NOT NULL,
    jenis_dokumen_spmi jenis_dokumen_spmi NOT NULL,

    -- ═══ DESKRIPSI & KONTEN ═══
    judul_dokumen VARCHAR(500) NOT NULL,
    deskripsi_dokumen TEXT,

    -- ═══ DOKUMEN LINKS ═══
    link_dokumen VARCHAR(500),
    link_laporan_audit VARCHAR(500),
    link_laporan_rtm VARCHAR(500),
    link_dokumen_peningkatan VARCHAR(500),

    -- ═══ SIKLUS SPMI ═══
    tahap_siklus tahap_siklus_spmi NOT NULL,
    tanggal_mulai_tahap DATE,
    tanggal_selesai_tahap DATE,

    -- ═══ METADATA ═══
    dibuat_oleh INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    ditinjau_oleh INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    disetujui_oleh INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    status_dokumen VARCHAR(50) DEFAULT 'Draft',

    catatan_review TEXT,
    catatan_perbaikan TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    UNIQUE(program_studi_id, nomor_dokumen)
);
CREATE INDEX idx_buku_spmi_ps ON buku_spmi(program_studi_id);
CREATE INDEX idx_buku_spmi_jenis ON buku_spmi(jenis_dokumen_spmi);
CREATE INDEX idx_buku_spmi_tahap ON buku_spmi(tahap_siklus);
CREATE INDEX idx_buku_spmi_tanggal ON buku_spmi(tanggal_dokumen);
CREATE INDEX idx_buku_spmi_status ON buku_spmi(status_dokumen);

### 27. spmi_audit_hasil (SPMI Audit Results)
-- Track hasil audit/evaluasi SPMI
CREATE TABLE spmi_audit_hasil (
    id SERIAL PRIMARY KEY,
    buku_spmi_id INTEGER NOT NULL REFERENCES buku_spmi(id) ON DELETE CASCADE,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),

    -- ═══ AUDIT IDENTITAS ═══
    nomor_audit VARCHAR(100) NOT NULL,
    tanggal_audit DATE NOT NULL,
    tipe_audit VARCHAR(100),  -- Internal/External/Follow-up

    -- ═══ TEMUAN & REKOMENDASI ═══
    deskripsi_temuan TEXT,
    tingkat_keparahan VARCHAR(50),  -- Critical/Major/Minor
    rekomendasi TEXT,

    -- ═══ TINDAK LANJUT ═══
    status_tindak_lanjut VARCHAR(50),  -- Open/In Progress/Closed
    tanggal_target_perbaikan DATE,
    bukti_perbaikan TEXT,
    tanggal_verifikasi DATE,

    -- ═══ METADATA ═══
    auditor_id INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    dibuat_oleh INTEGER REFERENCES persons(id) ON DELETE SET NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_spmi_audit_buku ON spmi_audit_hasil(buku_spmi_id);
CREATE INDEX idx_spmi_audit_ps ON spmi_audit_hasil(program_studi_id);
CREATE INDEX idx_spmi_audit_tanggal ON spmi_audit_hasil(tanggal_audit);
CREATE INDEX idx_spmi_audit_status ON spmi_audit_hasil(status_tindak_lanjut);

### 28. spmi_rtm_hasil (SPMI RTM - Rapat Tinjauan Manajemen Results)
-- Track hasil RTM (Management Review Meeting)
CREATE TABLE spmi_rtm_hasil (
    id SERIAL PRIMARY KEY,
    buku_spmi_id INTEGER NOT NULL REFERENCES buku_spmi(id) ON DELETE CASCADE,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),

    -- ═══ RTM IDENTITAS ═══
    nomor_rtm VARCHAR(100) NOT NULL,
    tanggal_rtm DATE NOT NULL,
    topik_utama VARCHAR(500),

    -- ═══ PESERTA ═══
    peserta TEXT,  -- JSON array: list peserta RTM
    pemimpin_rtm INTEGER REFERENCES persons(id) ON DELETE SET NULL,

    -- ═══ HASIL DISKUSI ═══
    isu_yang_diidentifikasi TEXT,
    keputusan_rtm TEXT,
    rekomendasi_rtm TEXT,

    -- ═══ TINDAK LANJUT ═══
    rencana_aksi TEXT,
    penanggung_jawab_aksi INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    tanggal_target_selesai DATE,

    -- ═══ METADATA ═══
    dibuat_oleh INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    status_rtm VARCHAR(50) DEFAULT 'Completed',

    catatan_penting TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_spmi_rtm_buku ON spmi_rtm_hasil(buku_spmi_id);
CREATE INDEX idx_spmi_rtm_ps ON spmi_rtm_hasil(program_studi_id);
CREATE INDEX idx_spmi_rtm_tanggal ON spmi_rtm_hasil(tanggal_rtm);

### 29. spmi_peningkatan (SPMI Improvement Actions)
-- Track peningkatan mutu berdasarkan audit/RTM/evaluasi
CREATE TABLE spmi_peningkatan (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    buku_spmi_id INTEGER REFERENCES buku_spmi(id) ON DELETE SET NULL,
    spmi_audit_hasil_id INTEGER REFERENCES spmi_audit_hasil(id) ON DELETE SET NULL,
    spmi_rtm_hasil_id INTEGER REFERENCES spmi_rtm_hasil(id) ON DELETE SET NULL,

    -- ═══ PENINGKATAN IDENTITAS ═══
    nomor_peningkatan VARCHAR(100) NOT NULL,
    tanggal_peningkatan DATE NOT NULL,
    deskripsi_peningkatan TEXT NOT NULL,

    -- ═══ AREA PENINGKATAN ═══
    area_peningkatan VARCHAR(255),  -- Kurikulum/Dosen/Fasilitas/Mahasiswa/dll
    target_peningkatan VARCHAR(500),
    indikator_keberhasilan TEXT,

    -- ═══ IMPLEMENTASI ═══
    rencana_implementasi TEXT,
    penanggung_jawab_id INTEGER REFERENCES persons(id) ON DELETE SET NULL,
    tanggal_mulai_implementasi DATE,
    tanggal_selesai_implementasi DATE,

    -- ═══ VERIFIKASI HASIL ═══
    hasil_implementasi TEXT,
    efektivitas_peningkatan VARCHAR(50),  -- Efektif/Cukup Efektif/Kurang Efektif
    bukti_hasil TEXT,
    tanggal_verifikasi DATE,

    -- ═══ METADATA ═══
    status_peningkatan VARCHAR(50) DEFAULT 'Planned',  -- Planned/In Progress/Completed/Verified
    dibuat_oleh INTEGER REFERENCES persons(id) ON DELETE SET NULL,

    catatan_penting TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    UNIQUE(program_studi_id, nomor_peningkatan)
);
CREATE INDEX idx_spmi_peningkatan_ps ON spmi_peningkatan(program_studi_id);
CREATE INDEX idx_spmi_peningkatan_buku ON spmi_peningkatan(buku_spmi_id);
CREATE INDEX idx_spmi_peningkatan_audit ON spmi_peningkatan(spmi_audit_hasil_id);
CREATE INDEX idx_spmi_peningkatan_rtm ON spmi_peningkatan(spmi_rtm_hasil_id);
CREATE INDEX idx_spmi_peningkatan_area ON spmi_peningkatan(area_peningkatan);
CREATE INDEX idx_spmi_peningkatan_status ON spmi_peningkatan(status_peningkatan);
CREATE INDEX idx_spmi_peningkatan_tanggal ON spmi_peningkatan(tanggal_peningkatan);

-- ============================================================================
-- SPMI VIEWS
-- ============================================================================

CREATE VIEW v_spmi_dokumen_by_tahap AS
SELECT
    bs.program_studi_id,
    ps.nama_ps,
    bs.tahap_siklus,
    bs.jenis_dokumen_spmi,
    COUNT(*) as jumlah_dokumen,
    SUM(CASE WHEN bs.status_dokumen = 'Draft' THEN 1 ELSE 0 END) as draft,
    SUM(CASE WHEN bs.status_dokumen = 'Approved' THEN 1 ELSE 0 END) as approved
FROM buku_spmi bs
JOIN program_studi ps ON bs.program_studi_id = ps.id
GROUP BY bs.program_studi_id, ps.nama_ps, bs.tahap_siklus, bs.jenis_dokumen_spmi
ORDER BY ps.nama_ps, bs.tahap_siklus;

CREATE VIEW v_spmi_audit_open_issues AS
SELECT
    sa.id,
    ps.nama_ps,
    sa.nomor_audit,
    sa.tanggal_audit,
    sa.deskripsi_temuan,
    sa.tingkat_keparahan,
    sa.tanggal_target_perbaikan,
    CASE WHEN sa.tanggal_target_perbaikan < CURRENT_DATE THEN 'OVERDUE' ELSE 'ON TRACK' END as urgency
FROM spmi_audit_hasil sa
JOIN program_studi ps ON sa.program_studi_id = ps.id
WHERE sa.status_tindak_lanjut != 'Closed'
ORDER BY sa.tingkat_keparahan DESC, sa.tanggal_target_perbaikan ASC;

CREATE VIEW v_spmi_peningkatan_status AS
SELECT
    sp.program_studi_id,
    ps.nama_ps,
    sp.area_peningkatan,
    sp.status_peningkatan,
    COUNT(*) as jumlah_peningkatan,
    COUNT(CASE WHEN sp.efektivitas_peningkatan = 'Efektif' THEN 1 END) as efektif,
    COUNT(CASE WHEN sp.efektivitas_peningkatan = 'Kurang Efektif' THEN 1 END) as kurang_efektif
FROM spmi_peningkatan sp
JOIN program_studi ps ON sp.program_studi_id = ps.id
GROUP BY sp.program_studi_id, ps.nama_ps, sp.area_peningkatan, sp.status_peningkatan
ORDER BY ps.nama_ps, sp.area_peningkatan;
