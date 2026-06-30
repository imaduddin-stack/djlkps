-- ============================================================================
-- LKPS v2.3 - REKONSTRUKSI SCHEMA
-- Dengan integrasi jenis_matakuliah ke tabel courses
-- Basic Science courses dihapus, digabung ke courses table
-- ============================================================================

-- =============== ENUM TYPES DEFINITION ===============

-- =============== INSTITUTIONAL ===============
CREATE TYPE vmts_type AS ENUM (
    'Visi PT', 'Misi PT', 'Visi UPPS', 'Visi PS', 'Strategi PS'
);

CREATE TYPE ps_status AS ENUM (
    'Akreditasi', 'Sertifikasi', 'Evaluasi Diri'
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

-- =============== CURRICULUM - BARU! ===============
CREATE TYPE jenis_matakuliah AS ENUM (
    'Basic Science',
    'Matakuliah Kompetensi',
    'Matakuliah Umum',
    'Matakuliah Dasar'
);

-- =============== RESEARCH & PUBLICATION ===============
CREATE TYPE research_activity_type_v2 AS ENUM (
    'Penelitian Dasar', 'Penelitian Terapan', 'Penelitian Pengembangan'
);

CREATE TYPE pkm_activity_type_v2 AS ENUM (
    'Training', 'Konsultasi', 'Pengembangan Masyarakat', 'Pelatihan Teknis', 'Pemberdayaan Ekonomi'
);

CREATE TYPE publication_type_v2 AS ENUM (
    'Jurnal Nasional Tidak Terakreditasi',
    'Jurnal Nasional Terakreditasi',
    'Jurnal Internasional',
    'Jurnal Internasional Bereputasi',
    'Prosiding Nasional/Wilayah',
    'Prosiding Internasional Tidak Terindeks',
    'Prosiding Scopus/WoS Internasional'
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
-- CORE TABLES (20)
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

### 6. courses (MODIFIED - Added jenis_matakuliah)
-- Tabel ini mengkonsolidasikan courses reguler dan basic_science_courses
-- dengan menggunakan enum jenis_matakuliah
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

### 9. faculty_profiles
CREATE TABLE faculty_profiles (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER REFERENCES program_studi(id) ON DELETE SET NULL,
    name VARCHAR(255) NOT NULL,
    nip VARCHAR(50) UNIQUE,
    academic_position VARCHAR(100),
    education_background TEXT,
    qualification_summary TEXT,
    research_interests TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_faculty_profiles_ps ON faculty_profiles(program_studi_id);

### 10. faculty_workload
CREATE TABLE faculty_workload (
    id SERIAL PRIMARY KEY,
    faculty_id INTEGER NOT NULL REFERENCES faculty_profiles(id),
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

### 12. research_activities
CREATE TABLE research_activities (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    faculty_id INTEGER REFERENCES faculty_profiles(id) ON DELETE SET NULL,
    title VARCHAR(500) NOT NULL,
    research_type research_type NOT NULL,
    budget NUMERIC(15, 2),
    start_date DATE NOT NULL,
    end_date DATE,
    description TEXT,
    funding_source VARCHAR(255),
    student_involvement BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT end_date_valid CHECK (end_date IS NULL OR end_date >= start_date)
);
CREATE INDEX idx_research_activities_ps ON research_activities(program_studi_id);
CREATE INDEX idx_research_activities_faculty ON research_activities(faculty_id);

### 13. scholarly_publications
CREATE TABLE scholarly_publications (
    id SERIAL PRIMARY KEY,
    faculty_id INTEGER NOT NULL REFERENCES faculty_profiles(id),
    title VARCHAR(500) NOT NULL,
    publication_type publication_type_v2 NOT NULL,
    publication_year INTEGER NOT NULL,
    issn_isbn VARCHAR(50),
    volume_issue VARCHAR(50),
    page_range VARCHAR(50),
    doi VARCHAR(100),
    sinta_rank sinta_rank,
    scopus_indexed BOOLEAN DEFAULT FALSE,
    citation_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_scholarly_publications_faculty ON scholarly_publications(faculty_id);
CREATE INDEX idx_scholarly_publications_year_type ON scholarly_publications(publication_year, publication_type);

### 14. research_outputs (Consolidated from 4f-1 to 4f-4)
CREATE TABLE research_outputs (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    faculty_id INTEGER REFERENCES faculty_profiles(id) ON DELETE SET NULL,
    output_type output_type_v2 NOT NULL,
    title VARCHAR(500) NOT NULL,
    researchers TEXT NOT NULL,
    output_status research_output_status NOT NULL DEFAULT 'Submitted',
    submission_year INTEGER NOT NULL,
    evidence_link VARCHAR(500) NOT NULL,
    commercialization_details TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_research_outputs_ps ON research_outputs(program_studi_id);
CREATE INDEX idx_research_outputs_type_status ON research_outputs(output_type, output_status);

### 15. community_service
CREATE TABLE community_service (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    faculty_id INTEGER REFERENCES faculty_profiles(id) ON DELETE SET NULL,
    activity_title VARCHAR(500) NOT NULL,
    service_type service_type NOT NULL,
    partner_institution VARCHAR(255),
    start_date DATE NOT NULL,
    end_date DATE,
    description TEXT,
    student_involvement BOOLEAN DEFAULT FALSE,
    beneficiary_count INTEGER,
    outcome_summary TEXT,
    evidence_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT end_date_valid CHECK (end_date IS NULL OR end_date >= start_date)
);
CREATE INDEX idx_community_service_ps ON community_service(program_studi_id);

### 16. student_outcomes
CREATE TABLE student_outcomes (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    academic_year VARCHAR(9) NOT NULL,
    enrollment_count_domestic INTEGER,
    enrollment_count_international INTEGER DEFAULT 0,
    graduation_count INTEGER,
    average_gpa NUMERIC(3, 2),
    study_duration_average NUMERIC(4, 2),
    graduation_achievement_rate NUMERIC(5, 2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(program_studi_id, academic_year)
);
CREATE INDEX idx_student_outcomes_ps_year ON student_outcomes(program_studi_id, academic_year);

### 17. alumni_outcomes
CREATE TABLE alumni_outcomes (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    graduation_year INTEGER NOT NULL,
    employment_rate NUMERIC(5, 2),
    average_job_waiting_time_months INTEGER,
    job_relevance_rate NUMERIC(5, 2),
    employer_satisfaction_score NUMERIC(3, 2),
    alumni_count INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(program_studi_id, graduation_year)
);
CREATE INDEX idx_alumni_outcomes_ps_year ON alumni_outcomes(program_studi_id, graduation_year);

### 18. accreditation_checklist (Consolidated from 4g-7b)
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

-- ============================================================================
-- RESEARCH & PUBLICATION TABLES (4)
-- ============================================================================

### 19. kegiatan_penelitian_pkm
CREATE TABLE kegiatan_penelitian_pkm (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),
    faculty_id INTEGER NOT NULL REFERENCES faculty_profiles(id),

    judul VARCHAR(500) NOT NULL,
    description TEXT,
    activity_type VARCHAR(20) NOT NULL,
    research_type research_activity_type_v2,
    pkm_type pkm_activity_type_v2,

    tahun_akademik VARCHAR(9) NOT NULL,
    tahun_penelitian SMALLINT,
    start_date DATE NOT NULL,
    end_date DATE,

    funding_source funding_source_v2 NOT NULL,
    amount_budget NUMERIC(15, 2),

    student_count INTEGER DEFAULT 0,
    mahasiswa_list TEXT,

    status VARCHAR(50),
    evidence_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT activity_type_check CHECK (activity_type IN ('Penelitian', 'PkM')),
    CONSTRAINT tahun_penelitian_check CHECK (tahun_penelitian >= 1 AND tahun_penelitian <= 3)
);
CREATE INDEX idx_kegiatan_ps ON kegiatan_penelitian_pkm(program_studi_id);
CREATE INDEX idx_kegiatan_faculty ON kegiatan_penelitian_pkm(faculty_id);
CREATE INDEX idx_kegiatan_tahun_akademik ON kegiatan_penelitian_pkm(tahun_akademik);
CREATE INDEX idx_kegiatan_tahun_penelitian ON kegiatan_penelitian_pkm(tahun_penelitian);
CREATE INDEX idx_kegiatan_activity_type ON kegiatan_penelitian_pkm(activity_type);
CREATE INDEX idx_kegiatan_funding ON kegiatan_penelitian_pkm(funding_source);

### 20. publikasi_dosen
CREATE TABLE publikasi_dosen (
    id SERIAL PRIMARY KEY,
    faculty_id INTEGER NOT NULL REFERENCES faculty_profiles(id),
    kegiatan_penelitian_pkm_id INTEGER REFERENCES kegiatan_penelitian_pkm(id) ON DELETE SET NULL,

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

    link_jurnal VARCHAR(500),
    evidence_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT tahun_publikasi_realistic CHECK (tahun_publikasi >= 2000)
);
CREATE INDEX idx_publikasi_dosen_faculty ON publikasi_dosen(faculty_id);
CREATE INDEX idx_publikasi_dosen_tahun ON publikasi_dosen(tahun_akademik);
CREATE INDEX idx_publikasi_dosen_jenis ON publikasi_dosen(jenis);
CREATE INDEX idx_publikasi_dosen_scopus ON publikasi_dosen(is_scopus);
CREATE INDEX idx_publikasi_dosen_kegiatan ON publikasi_dosen(kegiatan_penelitian_pkm_id);

### 21. publikasi_mahasiswa
CREATE TABLE publikasi_mahasiswa (
    id SERIAL PRIMARY KEY,

    nama_mahasiswa VARCHAR(255) NOT NULL,
    nim VARCHAR(50),
    angkatan SMALLINT,
    program_studi_id INTEGER REFERENCES program_studi(id) ON DELETE SET NULL,
    faculty_pembimbing_id INTEGER REFERENCES faculty_profiles(id) ON DELETE SET NULL,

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

    link_jurnal VARCHAR(500),
    evidence_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_publikasi_mahasiswa_faculty ON publikasi_mahasiswa(faculty_pembimbing_id);
CREATE INDEX idx_publikasi_mahasiswa_ps ON publikasi_mahasiswa(program_studi_id);
CREATE INDEX idx_publikasi_mahasiswa_tahun ON publikasi_mahasiswa(tahun_akademik);
CREATE INDEX idx_publikasi_mahasiswa_jenis ON publikasi_mahasiswa(jenis);

### 22. luaran
CREATE TABLE luaran (
    id SERIAL PRIMARY KEY,
    kegiatan_penelitian_pkm_id INTEGER NOT NULL REFERENCES kegiatan_penelitian_pkm(id),

    jenis output_type_v2 NOT NULL,
    deskripsi TEXT,
    nomor_identitas VARCHAR(100),
    keterangan VARCHAR(500),
    tanggal_perolehan DATE,

    inventor_author TEXT NOT NULL,
    status VARCHAR(50),
    link_bukti VARCHAR(500),

    is_commercialized BOOLEAN DEFAULT FALSE,
    commercialization_details TEXT,
    industry_partner VARCHAR(255),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_luaran_kegiatan ON luaran(kegiatan_penelitian_pkm_id);
CREATE INDEX idx_luaran_jenis ON luaran(jenis);
CREATE INDEX idx_luaran_tanggal ON luaran(tanggal_perolehan);

-- ============================================================================
-- STUDENT & ALUMNI TABLES (2)
-- ============================================================================

### 23. mahasiswa
CREATE TABLE mahasiswa (
    id SERIAL PRIMARY KEY,
    program_studi_id INTEGER NOT NULL REFERENCES program_studi(id),

    name VARCHAR(255) NOT NULL,
    nim VARCHAR(20) NOT NULL UNIQUE,
    email VARCHAR(255),
    phone VARCHAR(20),

    status mahasiswa_status NOT NULL DEFAULT 'Aktif',
    jenis_pendaftaran jenis_pendaftaran NOT NULL,
    angkatan SMALLINT NOT NULL,

    tgl_masuk DATE NOT NULL,
    tgl_lulus DATE,
    masa_studi_bulan SMALLINT GENERATED ALWAYS AS (
        CASE
            WHEN tgl_lulus IS NULL THEN NULL
            ELSE (EXTRACT(YEAR FROM tgl_lulus)::INTEGER * 12 + EXTRACT(MONTH FROM tgl_lulus)::INTEGER) -
                 (EXTRACT(YEAR FROM tgl_masuk)::INTEGER * 12 + EXTRACT(MONTH FROM tgl_masuk)::INTEGER)
        END
    ) STORED,

    ipk NUMERIC(3, 2),
    total_credits_completed SMALLINT DEFAULT 0,
    total_credits_required SMALLINT DEFAULT 144,

    address TEXT,
    city VARCHAR(100),
    province VARCHAR(100),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ipk_valid CHECK (ipk IS NULL OR (ipk >= 0 AND ipk <= 4.0)),
    CONSTRAINT tgl_lulus_after_masuk CHECK (tgl_lulus IS NULL OR tgl_lulus >= tgl_masuk)
);
CREATE INDEX idx_mahasiswa_ps ON mahasiswa(program_studi_id);
CREATE INDEX idx_mahasiswa_status ON mahasiswa(status);
CREATE INDEX idx_mahasiswa_nim ON mahasiswa(nim);
CREATE INDEX idx_mahasiswa_angkatan ON mahasiswa(angkatan);
CREATE INDEX idx_mahasiswa_tgl_lulus ON mahasiswa(tgl_lulus);

### 24. tracer_study
CREATE TABLE tracer_study (
    id SERIAL PRIMARY KEY,
    mahasiswa_id INTEGER NOT NULL REFERENCES mahasiswa(id),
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
-- AGGREGATION VIEWS - BASIC SCIENCE FILTER
-- ============================================================================

-- View untuk matakuliah Basic Science saja
CREATE VIEW v_courses_basic_science AS
SELECT
    c.id,
    c.curriculum_id,
    c.course_code,
    c.course_title,
    c.credit_hours,
    c.semester,
    c.jenis_matakuliah,
    c.documentation_link,
    c.created_at,
    c.updated_at
FROM courses c
WHERE c.jenis_matakuliah = 'Basic Science'
ORDER BY c.semester, c.course_code;

-- View untuk matakuliah Kompetensi
CREATE VIEW v_courses_kompetensi AS
SELECT
    c.id,
    c.curriculum_id,
    c.course_code,
    c.course_title,
    c.credit_hours,
    c.semester,
    c.jenis_matakuliah,
    c.documentation_link,
    c.created_at,
    c.updated_at
FROM courses c
WHERE c.jenis_matakuliah = 'Matakuliah Kompetensi'
ORDER BY c.semester, c.course_code;

-- View untuk matakuliah Dasar
CREATE VIEW v_courses_dasar AS
SELECT
    c.id,
    c.curriculum_id,
    c.course_code,
    c.course_title,
    c.credit_hours,
    c.semester,
    c.jenis_matakuliah,
    c.documentation_link,
    c.created_at,
    c.updated_at
FROM courses c
WHERE c.jenis_matakuliah = 'Matakuliah Dasar'
ORDER BY c.semester, c.course_code;

-- View untuk matakuliah Umum
CREATE VIEW v_courses_umum AS
SELECT
    c.id,
    c.curriculum_id,
    c.course_code,
    c.course_title,
    c.credit_hours,
    c.semester,
    c.jenis_matakuliah,
    c.documentation_link,
    c.created_at,
    c.updated_at
FROM courses c
WHERE c.jenis_matakuliah = 'Matakuliah Umum'
ORDER BY c.semester, c.course_code;

-- View untuk ringkasan semua matakuliah berdasarkan jenis
CREATE VIEW v_courses_summary_by_type AS
SELECT
    c.jenis_matakuliah,
    COUNT(*) as jumlah_matakuliah,
    SUM(c.credit_hours) as total_sks,
    COUNT(DISTINCT c.curriculum_id) as jumlah_kurikulum
FROM courses c
GROUP BY c.jenis_matakuliah
ORDER BY c.jenis_matakuliah;

-- View untuk basic science dengan detail kurikulum
CREATE VIEW v_basic_science_detailed AS
SELECT
    cur.id as curriculum_id,
    cur.curriculum_year,
    ps.id as program_studi_id,
    ps.nama_ps,
    c.id as course_id,
    c.course_code,
    c.course_title,
    c.credit_hours,
    c.semester,
    c.jenis_matakuliah
FROM courses c
JOIN curriculum cur ON c.curriculum_id = cur.id
JOIN program_studi ps ON cur.program_studi_id = ps.id
WHERE c.jenis_matakuliah = 'Basic Science'
ORDER BY ps.nama_ps, cur.curriculum_year, c.semester, c.course_code;

-- ============================================================================
-- MIGRATION HELPER - Map old basic_science_courses to courses
-- ============================================================================
-- Gunakan query ini untuk migrasi dari basic_science_courses yang lama:
-- INSERT INTO courses (curriculum_id, course_code, course_title, credit_hours, semester, jenis_matakuliah)
-- SELECT curriculum_id, course_code, course_title, sks, NULL, 'Basic Science'::jenis_matakuliah
-- FROM old_basic_science_courses;
