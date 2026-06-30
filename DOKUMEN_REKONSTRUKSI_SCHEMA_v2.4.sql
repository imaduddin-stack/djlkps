-- ============================================================================
-- LKPS v2.4 - REKONSTRUKSI SCHEMA DENGAN KONSOLIDASI TABEL
-- Berdasarkan perubahanfield.md
--
-- Perubahan Utama:
-- 1. Faculty Profile: Tambah field sertifikasi (SKIP, STRI)
-- 2. Konsolidasi Kegiatan: research_activities + community_service + kegiatan_penelitian_pkm → kegiatan_dosen
-- 3. Konsolidasi Publikasi: research_outputs + publikasi_dosen + scholarly_publications → publikasi_dosen
-- 4. Konsolidasi Person: faculty_profile + mahasiswa (dengan alumni sebagai status)
-- 5. Konsolidasi Outcomes: student_outcomes + alumni_outcomes + luaran → outcomes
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

-- =============== PUBLIKASI TYPE ===============
CREATE TYPE publication_type_v2 AS ENUM (
    'Jurnal Nasional Tidak Terakreditasi',
    'Jurnal Nasional Terakreditasi',
    'Jurnal Internasional',
    'Jurnal Internasional Bereputasi',
    'Prosiding Nasional/Wilayah',
    'Prosiding Internasional Tidak Terindeks',
    'Prosiding Scopus/WoS Internasional',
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

-- =============== OUTPUTS ===============
CREATE TYPE output_type_v2 AS ENUM (
    'HKI-Paten',
    'HKI-Paten Sederhana',
    'HKI-Hakcipta Design',
    'Teknologi Tepat Guna',
    'Buku ISBN',
    'Book Chapter'
);

CREATE TYPE research_output_status AS ENUM (
    'Submitted', 'Approved', 'Published', 'Commercialized'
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

-- ============================================================================
-- CORE TABLES (18)
-- ============================================================================

### 1. program_studi (Profile)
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

### 2. vmts (Visi Misi Tujuan Strategi)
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

### 3. kerjasama (Consolidated from 2a1, 2a2, 2a3)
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
    evidence_link VARCHAR(500) NOT NULL,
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
CREATE INDEX idx_courses_curriculum_jenis ON courses(curriculum_id, jenis_matakuliah);

### 7. course_integration
CREATE TABLE course_integration (
    id SERIAL PRIMARY KEY,
    course_id INTEGER NOT NULL REFERENCES courses(id),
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

### 9. persons (CONSOLIDATED: faculty_profiles + mahasiswa)
-- Base table untuk semua orang (dosen dan mahasiswa)
CREATE TABLE persons (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER REFERENCES program_studi(id) ON DELETE SET NULL,
    person_type person_type NOT NULL,

    -- Data Umum
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE,
    phone VARCHAR(20),
    address TEXT,
    city VARCHAR(100),
    province VARCHAR(100),

    -- Faculty-specific fields
    nip VARCHAR(50) UNIQUE,
    academic_position VARCHAR(100),
    education_background TEXT,
    qualification_summary TEXT,
    research_interests TEXT,

    -- Sertifikasi Insinyur (SKIP, STRI) - NEW
    lembaga_penerbit_sertifikasi VARCHAR(255),
    sertifikasi_insinyur sertifikasi_insinyur,
    nomor_sertifikasi VARCHAR(100),
    tanggal_sertifikasi DATE,
    tanggal_expired_sertifikasi DATE,

    -- Student-specific fields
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

### 11. support_staff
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

### 12. kegiatan_dosen (CONSOLIDATED: research_activities + community_service + kegiatan_penelitian_pkm)
-- Master table untuk semua kegiatan dosen (penelitian & pengabdian)
CREATE TABLE kegiatan_dosen (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    ketua_dosen_id INTEGER NOT NULL REFERENCES persons(id),

    judul VARCHAR(500) NOT NULL,
    jenis_kegiatan jenis_kegiatan_dosen NOT NULL,
    description TEXT,

    -- Jadwal
    tahun_akademik VARCHAR(9),
    tahun_penelitian SMALLINT,  -- 1, 2, 3 (TS-1, TS-2, TS-3) - untuk penelitian saja
    start_date DATE NOT NULL,
    end_date DATE,

    -- Dana
    funding_source funding_source_v2 NOT NULL,
    amount_budget NUMERIC(15, 2),

    -- Anggota & Mahasiswa
    anggota_dosen TEXT,  -- JSON array of faculty IDs
    student_count INTEGER DEFAULT 0,
    mahasiswa_list TEXT,  -- JSON array of student data

    -- PkM-specific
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
CREATE INDEX idx_kegiatan_tahun_akademik ON kegiatan_dosen(tahun_akademik);
CREATE INDEX idx_kegiatan_tahun_penelitian ON kegiatan_dosen(tahun_penelitian);
CREATE INDEX idx_kegiatan_funding ON kegiatan_dosen(funding_source);

### 13. publikasi_dosen (CONSOLIDATED: publikasi_dosen + scholarly_publications + research_outputs)
-- Master table untuk semua publikasi & luaran dari kegiatan dosen
CREATE TABLE publikasi_dosen (
    id SERIAL PRIMARY KEY,
    kegiatan_dosen_id INTEGER NOT NULL REFERENCES kegiatan_dosen(id) ON DELETE CASCADE,
    author_dosen_id INTEGER NOT NULL REFERENCES persons(id),

    judul VARCHAR(500) NOT NULL,
    jenis publication_type_v2 NOT NULL,
    tahun_publikasi INTEGER NOT NULL,
    tahun_akademik VARCHAR(9),

    -- Untuk publikasi jurnal/prosiding
    nama_jurnal_konferensi VARCHAR(500),
    volume_issue VARCHAR(50),
    page_range VARCHAR(50),
    doi VARCHAR(100),
    issn_isbn VARCHAR(50),

    -- Indexing
    is_scopus BOOLEAN DEFAULT FALSE,
    is_wos BOOLEAN DEFAULT FALSE,
    sinta_rank sinta_rank,
    citation_count INTEGER DEFAULT 0,

    -- Untuk HKI & Luaran
    nomor_identitas VARCHAR(100),
    keterangan VARCHAR(500),
    tanggal_perolehan DATE,
    inventor_author TEXT,

    -- Komersial
    is_commercialized BOOLEAN DEFAULT FALSE,
    commercialization_details TEXT,
    industry_partner VARCHAR(255),
    output_status research_output_status DEFAULT 'Submitted',

    link_bukti VARCHAR(500),
    link_jurnal VARCHAR(500),
    evidence_link VARCHAR(500),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT tahun_publikasi_realistic CHECK (tahun_publikasi >= 2000)
);
CREATE INDEX idx_publikasi_kegiatan ON publikasi_dosen(kegiatan_dosen_id);
CREATE INDEX idx_publikasi_author ON publikasi_dosen(author_dosen_id);
CREATE INDEX idx_publikasi_jenis ON publikasi_dosen(jenis);
CREATE INDEX idx_publikasi_tahun ON publikasi_dosen(tahun_publikasi);
CREATE INDEX idx_publikasi_scopus ON publikasi_dosen(is_scopus);

### 14. outcomes (CONSOLIDATED: student_outcomes + alumni_outcomes + luaran outcomes)
-- Master table untuk semua outcomes (mahasiswa, alumni, kegiatan)
CREATE TABLE outcomes (
    id SERIAL PRIMARY KEY,
    person_id INTEGER REFERENCES persons(id) ON DELETE CASCADE,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    kegiatan_dosen_id INTEGER REFERENCES kegiatan_dosen(id) ON DELETE SET NULL,

    outcome_type VARCHAR(50),  -- 'Student', 'Alumni', 'Research', 'Community_Service'
    academic_year VARCHAR(9),
    graduation_year SMALLINT,

    -- Student/Alumni outcomes
    enrollment_count_domestic INTEGER,
    enrollment_count_international INTEGER,
    graduation_count INTEGER,
    average_gpa NUMERIC(3, 2),
    study_duration_average NUMERIC(4, 2),
    graduation_achievement_rate NUMERIC(5, 2),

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

    competency_technical NUMERIC(3, 2),
    competency_soft_skills NUMERIC(3, 2),
    competency_english NUMERIC(3, 2),
    competency_overall NUMERIC(3, 2),
    improvement_suggestions TEXT,

    further_study_status VARCHAR(50),
    further_study_institution VARCHAR(255),

    salary_min NUMERIC(15, 2),
    salary_max NUMERIC(15, 2),

    alumni_count INTEGER,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT satisfaction_valid CHECK (employer_satisfaction_score IS NULL OR (employer_satisfaction_score >= 1 AND employer_satisfaction_score <= 5))
);
CREATE INDEX idx_outcomes_person ON outcomes(person_id);
CREATE INDEX idx_outcomes_ps ON outcomes(program_studi_id);
CREATE INDEX idx_outcomes_kegiatan ON outcomes(kegiatan_dosen_id);
CREATE INDEX idx_outcomes_grad_year ON outcomes(graduation_year);
CREATE INDEX idx_outcomes_employment ON outcomes(employment_status);
CREATE INDEX idx_outcomes_type ON outcomes(outcome_type);

### 15. accreditation_checklist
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
CREATE INDEX idx_accreditation_checklist_category ON accreditation_checklist(category_code);
CREATE INDEX idx_accreditation_checklist_status ON accreditation_checklist(completion_status);

### 16. tracer_study
-- Simplified: Use outcomes table instead for alumni tracking
-- Keep this for backward compatibility or reference historical tracer data
CREATE TABLE tracer_study (
    id SERIAL PRIMARY KEY,
    mahasiswa_id INTEGER NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),

    graduation_year SMALLINT NOT NULL,
    survey_date DATE,
    survey_method VARCHAR(50),

    employment_status employment_status_v2 NOT NULL,
    job_waiting_time_months SMALLINT,
    job_relevance job_relevance,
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

    competency_technical NUMERIC(3, 2),
    competency_soft_skills NUMERIC(3, 2),
    competency_english NUMERIC(3, 2),
    competency_overall NUMERIC(3, 2),
    improvement_suggestions TEXT,

    further_study_status VARCHAR(50),
    further_study_institution VARCHAR(255),

    salary_min NUMERIC(15, 2),
    salary_max NUMERIC(15, 2),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT satisfaction_valid CHECK (employer_satisfaction_score IS NULL OR (employer_satisfaction_score >= 1 AND employer_satisfaction_score <= 5)),
    CONSTRAINT waiting_time_positive CHECK (job_waiting_time_months IS NULL OR job_waiting_time_months >= 0),
    UNIQUE(mahasiswa_id, graduation_year)
);
CREATE INDEX idx_tracer_mahasiswa ON tracer_study(mahasiswa_id);
CREATE INDEX idx_tracer_ps ON tracer_study(program_studi_id);
CREATE INDEX idx_tracer_grad_year ON tracer_study(graduation_year);
CREATE INDEX idx_tracer_employment ON tracer_study(employment_status);

-- ============================================================================
-- CONVENIENCE VIEWS FOR BACKWARD COMPATIBILITY
-- ============================================================================

### View: faculty_profiles (untuk backward compatibility)
CREATE VIEW faculty_profiles AS
SELECT
    id,
    program_studi_id,
    name,
    nip,
    academic_position,
    education_background,
    qualification_summary,
    research_interests,
    lembaga_penerbit_sertifikasi,
    sertifikasi_insinyur,
    nomor_sertifikasi,
    tanggal_sertifikasi,
    tanggal_expired_sertifikasi,
    created_at,
    updated_at
FROM persons
WHERE person_type = 'Faculty'
ORDER BY name;

### View: mahasiswa (untuk backward compatibility)
CREATE VIEW mahasiswa AS
SELECT
    id,
    program_studi_id,
    name,
    nim,
    email,
    phone,
    status,
    jenis_pendaftaran,
    angkatan,
    tgl_masuk,
    tgl_lulus,
    ipk,
    total_credits_completed,
    address,
    city,
    province,
    created_at,
    updated_at
FROM persons
WHERE person_type = 'Student'
ORDER BY angkatan, name;

### View: alumni (Mahasiswa dengan status Lulus)
CREATE VIEW alumni AS
SELECT
    id,
    program_studi_id,
    name,
    nim,
    email,
    phone,
    jenis_pendaftaran,
    angkatan,
    tgl_masuk,
    tgl_lulus,
    ipk,
    total_credits_completed,
    address,
    city,
    province,
    created_at,
    updated_at
FROM persons
WHERE person_type = 'Student' AND status = 'Lulus'
ORDER BY tgl_lulus DESC;

### View: kegiatan_penelitian (Penelitian saja)
CREATE VIEW kegiatan_penelitian AS
SELECT * FROM kegiatan_dosen
WHERE jenis_kegiatan IN ('Penelitian Dasar', 'Penelitian Terapan', 'Penelitian Pengembangan')
ORDER BY start_date DESC;

### View: kegiatan_pkm (PkM saja)
CREATE VIEW kegiatan_pkm AS
SELECT * FROM kegiatan_dosen
WHERE jenis_kegiatan LIKE 'PkM%'
ORDER BY start_date DESC;

### View: publikasi (semua publikasi dari kegiatan)
CREATE VIEW publikasi AS
SELECT
    p.id,
    p.kegiatan_dosen_id,
    k.judul as kegiatan_judul,
    p.author_dosen_id,
    author.name as author_name,
    p.judul,
    p.jenis,
    p.tahun_publikasi,
    p.is_scopus,
    p.is_wos,
    p.citation_count,
    p.output_status,
    p.created_at,
    p.updated_at
FROM publikasi_dosen p
JOIN kegiatan_dosen k ON p.kegiatan_dosen_id = k.id
JOIN persons author ON p.author_dosen_id = author.id
ORDER BY p.tahun_publikasi DESC, p.judul;

### View: alumni_employment
CREATE VIEW alumni_employment AS
SELECT
    p.id,
    p.nim,
    p.name,
    p.tgl_lulus,
    o.employment_status,
    o.job_title,
    o.workplace_name,
    o.job_waiting_time_months,
    o.job_relevance,
    o.employer_satisfaction_score,
    o.salary_min,
    o.salary_max,
    o.competency_overall,
    o.created_at,
    o.updated_at
FROM persons p
LEFT JOIN outcomes o ON p.id = o.person_id AND o.outcome_type = 'Alumni'
WHERE p.person_type = 'Student' AND p.status = 'Lulus'
ORDER BY p.tgl_lulus DESC;

-- ============================================================================
-- DATA MIGRATION HELPERS
-- ============================================================================

/*
-- MIGRASI DARI SKEMA v2.3 KE v2.4

-- 1. Migrasi Faculty Profiles ke Persons
INSERT INTO persons (
    program_studi_id, person_type, name, email, phone,
    nip, academic_position, education_background, qualification_summary, research_interests,
    lembaga_penerbit_sertifikasi, sertifikasi_insinyur, nomor_sertifikasi, tanggal_sertifikasi,
    created_at, updated_at
)
SELECT
    program_studi_id, 'Faculty'::person_type, name, NULL, NULL,
    nip, academic_position, education_background, qualification_summary, research_interests,
    NULL, NULL, NULL, NULL,
    created_at, updated_at
FROM old_faculty_profiles;

-- 2. Migrasi Mahasiswa ke Persons
INSERT INTO persons (
    program_studi_id, person_type, name, email, phone, address, city, province,
    nim, status, jenis_pendaftaran, angkatan, tgl_masuk, tgl_lulus, ipk,
    total_credits_completed, total_credits_required,
    created_at, updated_at
)
SELECT
    program_studi_id, 'Student'::person_type, name, email, phone, address, city, province,
    nim, status, jenis_pendaftaran, angkatan, tgl_masuk, tgl_lulus, ipk,
    total_credits_completed, total_credits_required,
    created_at, updated_at
FROM old_mahasiswa;

-- 3. Konsolidasi Kegiatan (research_activities + community_service + kegiatan_penelitian_pkm → kegiatan_dosen)
-- Mapping research_activities
INSERT INTO kegiatan_dosen (
    program_studi_id, ketua_dosen_id, judul, jenis_kegiatan, description,
    start_date, end_date, funding_source, amount_budget, status, evidence_link,
    created_at, updated_at
)
SELECT
    program_studi_id, faculty_id, title,
    CASE research_type
        WHEN 'Basic' THEN 'Penelitian Dasar'::jenis_kegiatan_dosen
        WHEN 'Applied' THEN 'Penelitian Terapan'::jenis_kegiatan_dosen
        WHEN 'Development' THEN 'Penelitian Pengembangan'::jenis_kegiatan_dosen
    END,
    description, start_date, end_date, 'Perguruan Tinggi/Mandiri'::funding_source_v2,
    budget, 'Completed', NULL,
    created_at, updated_at
FROM old_research_activities;

-- 4. Konsolidasi Publikasi (publikasi_dosen + scholarly_publications + research_outputs)
INSERT INTO publikasi_dosen (
    kegiatan_dosen_id, author_dosen_id, judul, jenis, tahun_publikasi,
    nama_jurnal_konferensi, volume_issue, page_range, doi, issn_isbn,
    is_scopus, sinta_rank, citation_count, evidence_link,
    created_at, updated_at
)
SELECT
    NULL, faculty_id, judul, jenis, tahun_publikasi,
    nama_jurnal_konferensi, volume_issue, page_range, doi, issn_isbn,
    is_scopus, sinta_rank, citation_count, evidence_link,
    created_at, updated_at
FROM old_publikasi_dosen;

*/
