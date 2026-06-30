# Rekonstruksi Database Schema v2.3
## Perubahan Utama dari v2.2

---

## 📋 Ringkasan Perubahan

### ✅ Konsolidasi Tabel Matakuliah

**Sebelumnya (v2.2):**
- `courses` - Matakuliah reguler
- `basic_science_courses` - Matakuliah dasar sains (duplikasi struktur)
- 2 tabel terpisah dengan kolom hampir identik

**Sesudah (v2.3):**
- Satu tabel `courses` dengan kolom tambahan `jenis_matakuliah`
- Eliminasi 1 tabel duplikat
- Normalisasi penuh dengan ENUM type

---

## 🔧 ENUM Baru: `jenis_matakuliah`

```sql
CREATE TYPE jenis_matakuliah AS ENUM (
    'Basic Science',
    'Matakuliah Kompetensi',
    'Matakuliah Umum',
    'Matakuliah Dasar'
);
```

**Nilai Valid:**
- `'Basic Science'` - Matakuliah sains dasar (Matematika, Fisika, Kimia, dll)
- `'Matakuliah Kompetensi'` - Matakuliah inti kompetensi program studi
- `'Matakuliah Umum'` - Matakuliah umum/general education
- `'Matakuliah Dasar'` - Matakuliah dasar program studi

---

## 📊 Perubahan Struktur Tabel `courses`

### Kolom Lama (sebelum v2.3)
```sql
CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    curriculum_id INTEGER NOT NULL REFERENCES curriculum(id),
    course_code VARCHAR(50) NOT NULL,
    course_title VARCHAR(255) NOT NULL,
    credit_hours INTEGER NOT NULL,
    semester INTEGER,
    documentation_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(curriculum_id, course_code)
);
```

### Kolom Baru (v2.3)
```sql
CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    curriculum_id INTEGER NOT NULL REFERENCES curriculum(id),
    course_code VARCHAR(50) NOT NULL,
    course_title VARCHAR(255) NOT NULL,
    credit_hours INTEGER NOT NULL,
    semester INTEGER,
    jenis_matakuliah jenis_matakuliah NOT NULL DEFAULT 'Matakuliah Umum',  -- ✨ BARU
    documentation_link VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(curriculum_id, course_code)
);
```

### Index Baru
```sql
-- Filter cepat berdasarkan jenis matakuliah
CREATE INDEX idx_courses_jenis_matakuliah ON courses(jenis_matakuliah);

-- Query kombinasi kurikulum + jenis
CREATE INDEX idx_courses_curriculum_jenis ON courses(curriculum_id, jenis_matakuliah);
```

---

## 📱 Views untuk Filtering

### 1. **v_courses_basic_science** - Matakuliah Basic Science
```sql
SELECT * FROM v_courses_basic_science;
-- Filter: WHERE c.jenis_matakuliah = 'Basic Science'
-- Gunakan untuk: Laporan matakuliah sains dasar per kurikulum
```

### 2. **v_courses_kompetensi** - Matakuliah Kompetensi
```sql
SELECT * FROM v_courses_kompetensi;
-- Filter: WHERE c.jenis_matakuliah = 'Matakuliah Kompetensi'
```

### 3. **v_courses_dasar** - Matakuliah Dasar
```sql
SELECT * FROM v_courses_dasar;
-- Filter: WHERE c.jenis_matakuliah = 'Matakuliah Dasar'
```

### 4. **v_courses_umum** - Matakuliah Umum
```sql
SELECT * FROM v_courses_umum;
-- Filter: WHERE c.jenis_matakuliah = 'Matakuliah Umum'
```

### 5. **v_courses_summary_by_type** - Ringkasan per Jenis
```sql
SELECT * FROM v_courses_summary_by_type;
-- Output:
-- jenis_matakuliah | jumlah_matakuliah | total_sks | jumlah_kurikulum
```

### 6. **v_basic_science_detailed** - Detail Basic Science + Kurikulum
```sql
SELECT * FROM v_basic_science_detailed;
-- Menampilkan: program_studi, curriculum_year, course details
```

---

## 🔄 Migrasi Data

### Dari `basic_science_courses` ke `courses`
```sql
-- Migrasi data lama ke struktur baru
INSERT INTO courses (
    curriculum_id,
    course_code,
    course_title,
    credit_hours,
    semester,
    jenis_matakuliah,
    documentation_link,
    created_at,
    updated_at
)
SELECT
    curriculum_id,
    course_code,
    course_title,
    sks,                           -- column baru: credit_hours
    NULL,                          -- semester: unknown in old table
    'Basic Science'::jenis_matakuliah,  -- nilai tetap untuk data lama
    NULL,
    created_at,
    updated_at
FROM old_basic_science_courses;

-- Kemudian hapus tabel lama
DROP TABLE IF EXISTS basic_science_courses;
```

### Untuk Matakuliah Reguler Existing
```sql
-- Update default value untuk courses yang sudah ada
UPDATE courses
SET jenis_matakuliah = 'Matakuliah Kompetensi'
WHERE jenis_matakuliah IS NULL
  AND curriculum_id IN (
      SELECT id FROM curriculum WHERE curriculum_year >= 2020
  );
```

---

## 📈 Keuntungan Perubahan

| Aspek | v2.2 | v2.3 |
|-------|------|------|
| **Jumlah Tabel Kurikulum** | 5 | 4 |
| **Reduksi Tabel** | - | -1 (20%) |
| **Fleksibilitas Jenis** | Hardcoded | Configurable via ENUM |
| **Query Basic Science** | `FROM basic_science_courses` | `FROM courses WHERE jenis_matakuliah = 'Basic Science'` |
| **Konsistensi Data** | Duplikasi struktur | Single source of truth |
| **Performance Index** | 3 indexes | 5 indexes |

---

## ⚠️ Backward Compatibility

Jika aplikasi lama mengakses `basic_science_courses`, buat view untuk kompatibilitas:

```sql
-- VIEW UNTUK KOMPATIBILITAS BACKWARD
CREATE VIEW basic_science_courses AS
SELECT
    id,
    curriculum_id,
    course_code,
    course_title,
    credit_hours as sks,
    NULL as integrated_in_curriculum,
    created_at,
    updated_at
FROM courses
WHERE jenis_matakuliah = 'Basic Science';
```

---

## 🔍 Validasi Setelah Migrasi

### 1. Verifikasi Jumlah Baris
```sql
-- Pastikan semua data termigrasi
SELECT COUNT(*) FROM courses WHERE jenis_matakuliah = 'Basic Science';
-- Should equal: COUNT(*) FROM old_basic_science_courses
```

### 2. Verifikasi ENUM Values
```sql
-- Pastikan tidak ada nilai invalid
SELECT DISTINCT jenis_matakuliah FROM courses;
-- Harus hanya menampilkan: Basic Science, Matakuliah Kompetensi, Matakuliah Umum, Matakuliah Dasar
```

### 3. Test Views
```sql
-- Semua view harus return hasil tanpa error
SELECT COUNT(*) FROM v_courses_basic_science;
SELECT COUNT(*) FROM v_courses_kompetensi;
SELECT COUNT(*) FROM v_courses_dasar;
SELECT COUNT(*) FROM v_courses_umum;
SELECT COUNT(*) FROM v_courses_summary_by_type;
SELECT COUNT(*) FROM v_basic_science_detailed;
```

### 4. Verifikasi Foreign Keys
```sql
-- Tidak boleh ada orphan records
SELECT COUNT(*) FROM courses c
LEFT JOIN curriculum cur ON c.curriculum_id = cur.id
WHERE cur.id IS NULL;
-- Should return: 0
```

---

## 📝 SQL Scripts Tersedia

### File Utama
- **DOKUMEN_REKONSTRUKSI_SCHEMA_v2.3.sql** - Script lengkap DDL + DML

### Fitur DDL
- ✅ 27 ENUM types (+ 1 baru: jenis_matakuliah)
- ✅ 24 Core + Research + Student tables
- ✅ 70+ Performance indexes
- ✅ 6 New views untuk Basic Science filtering

### Fitur Migrasi
- ✅ Helper query untuk konsolidasi basic_science_courses
- ✅ Validation queries
- ✅ Backward compatibility view template

---

## 📌 Checklist Implementasi

- [ ] Backup database v2.2
- [ ] Buat database baru v2.3
- [ ] Execute DOKUMEN_REKONSTRUKSI_SCHEMA_v2.3.sql
- [ ] Migrasi data dari basic_science_courses
- [ ] Migrasi data courses existing + set jenis_matakuliah
- [ ] Run validasi queries
- [ ] Test semua views
- [ ] Update aplikasi untuk filter `jenis_matakuliah`
- [ ] Hapus table basic_science_courses dari old database
- [ ] Archive backup

---

**Status: READY FOR DEPLOYMENT** ✅

**Created:** 2026-06-30  
**Schema Version:** 2.3  
**Change Summary:** Konsolidasi courses + basic_science_courses dengan ENUM jenis_matakuliah
