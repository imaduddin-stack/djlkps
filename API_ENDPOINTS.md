# 📚 LKPS API Documentation

**Version:** 1.0.0  
**Base URL:** `http://localhost:8000/api`  
**Last Updated:** 2026-06-30

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Authentication](#authentication)
3. [Profil Endpoints](#profil-endpoints)
4. [Kegiatan Endpoints](#kegiatan-endpoints)
5. [Documentation](#documentation)
6. [Query Parameters](#query-parameters)
7. [Request/Response Examples](#requestresponse-examples)
8. [Error Handling](#error-handling)
9. [Pagination](#pagination)
10. [Future Endpoints](#future-endpoints)

---

## Overview

### API Structure
```
/api/
├── v1/
│   ├── profil/
│   ├── kegiatan/
│   ├── luaran/ (coming soon)
│   ├── sarpras/ (coming soon)
│   ├── spmi/ (coming soon)
│   └── dokumen/ (coming soon)
├── auth/
├── docs/ (Swagger UI)
└── schema/ (OpenAPI)
```

### Features
- ✅ Token-based Authentication
- ✅ Pagination (default 20 items/page)
- ✅ Filtering & Search
- ✅ Ordering/Sorting
- ✅ Document Attachment (via custom actions)
- ✅ Swagger UI Documentation
- ✅ OpenAPI 3.0 Schema
- ✅ CORS enabled
- ✅ Global Rate Limiting (100/hour anon, 1000/hour user)

### Authentication Methods
- Token Authentication (recommended for mobile)
- Session Authentication (for web browser)

---

## Authentication

### Login
Endpoint untuk mendapatkan authentication token.

```http
POST /api/auth/login/
Content-Type: application/json

{
  "username": "admin",
  "password": "password123"
}
```

**Response (200 OK):**
```json
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "first_name": "Admin",
    "last_name": "User"
  }
}
```

**Error Response (401):**
```json
{
  "detail": "Username atau password salah"
}
```

### Logout
Invalidate token dan logout.

```http
POST /api/auth/logout/
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

**Response (200 OK):**
```json
{
  "detail": "Berhasil logout"
}
```

### Get Current User
Get informasi user yang sedang login.

```http
GET /api/auth/user/
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@example.com",
  "first_name": "Admin",
  "last_name": "User"
}
```

---

## Profil Endpoints

### Program Studi

#### List Program Studi
List semua program studi dengan pagination.

```http
GET /api/v1/profil/program-studi/
Authorization: Token <token>
```

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `status_peringkat` (string): Filter by status (Akreditasi, Sertifikasi, Evaluasi Diri)
- `search` (string): Search in nama_ps
- `ordering` (string): Order by field (nama_ps, -created_at, dll)

**Response (200 OK):**
```json
{
  "count": 5,
  "next": "http://localhost:8000/api/v1/profil/program-studi/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "nama_ps": "Teknik Informatika",
      "status_peringkat": "Akreditasi",
      "sk_number": "SK/001/2024",
      "sk_date": "2024-01-15",
      "expiry_date": "2027-01-15",
      "description": "Program Studi Teknik Informatika",
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### Create Program Studi
Create program studi baru (admin only).

```http
POST /api/v1/profil/program-studi/
Authorization: Token <token>
Content-Type: application/json

{
  "nama_ps": "Teknik Mesin",
  "status_peringkat": "Akreditasi",
  "sk_number": "SK/002/2024",
  "sk_date": "2024-02-01",
  "expiry_date": "2027-02-01",
  "description": "Program Studi Teknik Mesin"
}
```

**Response (201 Created):**
```json
{
  "id": 2,
  "nama_ps": "Teknik Mesin",
  "status_peringkat": "Akreditasi",
  "sk_number": "SK/002/2024",
  "sk_date": "2024-02-01",
  "expiry_date": "2027-02-01",
  "description": "Program Studi Teknik Mesin",
  "created_at": "2024-02-01T10:30:00Z",
  "updated_at": "2024-02-01T10:30:00Z"
}
```

#### Detail Program Studi
Get detail program studi berdasarkan ID.

```http
GET /api/v1/profil/program-studi/{id}/
Authorization: Token <token>
```

**Response (200 OK):**
```json
{
  "id": 1,
  "nama_ps": "Teknik Informatika",
  "status_peringkat": "Akreditasi",
  "sk_number": "SK/001/2024",
  "sk_date": "2024-01-15",
  "expiry_date": "2027-01-15",
  "description": "Program Studi Teknik Informatika",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

#### Update Program Studi
Update program studi (admin only).

```http
PUT /api/v1/profil/program-studi/{id}/
Authorization: Token <token>
Content-Type: application/json

{
  "nama_ps": "Teknik Informatika",
  "status_peringkat": "Akreditasi",
  "sk_number": "SK/001/2024",
  "sk_date": "2024-01-15",
  "expiry_date": "2027-01-15",
  "description": "Program Studi Teknik Informatika (Updated)"
}
```

**Response (200 OK):** Same as detail

#### Partial Update Program Studi
Update sebagian field (admin only).

```http
PATCH /api/v1/profil/program-studi/{id}/
Authorization: Token <token>
Content-Type: application/json

{
  "status_peringkat": "Sertifikasi"
}
```

**Response (200 OK):** Same as detail

#### Delete Program Studi
Delete program studi (admin only).

```http
DELETE /api/v1/profil/program-studi/{id}/
Authorization: Token <token>
```

**Response (204 No Content)**

---

### Mitra

#### List Mitra
List semua mitra dengan pagination.

```http
GET /api/v1/profil/mitra/
Authorization: Token <token>
```

**Query Parameters:**
- `page` (int): Page number
- `jenis_mitra` (string): Filter by jenis mitra (Perguruan Tinggi, Industri, dll)
- `negara` (string): Filter by negara
- `search` (string): Search in nama_mitra, contact_person, email
- `ordering` (string): Order by field

**Response (200 OK):**
```json
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "nama_mitra": "PT Telkom Indonesia",
      "jenis_mitra": "Industri",
      "alamat": "Jl. Gatot Subroto No. 40",
      "kota": "Jakarta",
      "provinsi": "DKI Jakarta",
      "negara": "Indonesia",
      "contact_person": "Budi Santoso",
      "email": "budi@telkom.co.id",
      "phone": "021-1234567",
      "website": "https://www.telkom.co.id",
      "deskripsi": "Perusahaan telekomunikasi terkemuka",
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### Create Mitra
Create mitra baru (admin only).

```http
POST /api/v1/profil/mitra/
Authorization: Token <token>
Content-Type: application/json

{
  "nama_mitra": "Universitas Gadjah Mada",
  "jenis_mitra": "Perguruan Tinggi",
  "alamat": "Bulaksumur",
  "kota": "Yogyakarta",
  "provinsi": "DI Yogyakarta",
  "negara": "Indonesia",
  "contact_person": "Prof. Dr. Ir. Panut Mulyono",
  "email": "contact@ugm.ac.id",
  "phone": "0274-902000",
  "website": "https://www.ugm.ac.id",
  "deskripsi": "Universitas terkemuka di Indonesia"
}
```

**Response (201 Created):** Same structure as list

#### Detail Mitra
```http
GET /api/v1/profil/mitra/{id}/
Authorization: Token <token>
```

#### Update Mitra
```http
PUT /api/v1/profil/mitra/{id}/
Authorization: Token <token>
Content-Type: application/json
```

#### Partial Update Mitra
```http
PATCH /api/v1/profil/mitra/{id}/
Authorization: Token <token>
Content-Type: application/json
```

#### Delete Mitra
```http
DELETE /api/v1/profil/mitra/{id}/
Authorization: Token <token>
```

---

### Dosen (Read Only)

#### List Dosen
```http
GET /api/v1/profil/dosen/
Authorization: Token <token>
```

**Query Parameters:**
- `page` (int): Page number
- `program_studi` (int): Filter by program studi ID
- `kategori_dosen` (string): Filter by kategori (Tetap, Tidak Tetap, Luar Biasa)
- `search` (string): Search in name, nidn, bidang_keahlian
- `ordering` (string): Order by field

**Response (200 OK):**
```json
{
  "count": 10,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 2,
      "name": "Dr. Ahmad Wijaya",
      "program_studi": 1,
      "program_studi_detail": {
        "id": 1,
        "nama_ps": "Teknik Informatika",
        "status_peringkat": "Akreditasi"
      },
      "nidn": "0012018501",
      "nidk": null,
      "kategori_dosen": "Dosen Tetap",
      "academic_position": "Lektor Kepala",
      "research_interests": "Artificial Intelligence, Machine Learning",
      "bidang_keahlian": "AI/ML",
      "perusahaan_industri": null,
      "sertifikasi_insinyur": "SKIP",
      "nomor_sertifikasi_insinyur": "1234567890",
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### Detail Dosen
```http
GET /api/v1/profil/dosen/{id}/
Authorization: Token <token>
```

#### Get Dosen Dokumentasi
Get semua dokumen yang terkait dengan dosen.

```http
GET /api/v1/profil/dosen/{id}/dokumentasi/
Authorization: Token <token>
```

**Response (200 OK):**
```json
{
  "dosen": {
    "id": 2,
    "name": "Dr. Ahmad Wijaya",
    "program_studi": 1,
    "kategori_dosen": "Dosen Tetap"
  },
  "dokumen_count": 3,
  "dokumen_ids": [1, 2, 5]
}
```

---

### Mahasiswa (Read Only)

#### List Mahasiswa
```http
GET /api/v1/profil/mahasiswa/
Authorization: Token <token>
```

**Query Parameters:**
- `page` (int): Page number
- `program_studi` (int): Filter by program studi ID
- `status` (string): Filter by status (Aktif, Lulus, Keluar, Undur)
- `angkatan` (int): Filter by angkatan
- `search` (string): Search in name, nim
- `ordering` (string): Order by field

**Response (200 OK):**
```json
{
  "count": 100,
  "next": "http://localhost:8000/api/v1/profil/mahasiswa/?page=2",
  "previous": null,
  "results": [
    {
      "id": 100,
      "name": "Budi Santoso",
      "nim": "201001001",
      "program_studi": 1,
      "program_studi_detail": {
        "id": 1,
        "nama_ps": "Teknik Informatika",
        "status_peringkat": "Akreditasi"
      },
      "status": "Aktif",
      "jenis_pendaftaran": "Regular",
      "angkatan": 2020,
      "tgl_masuk": "2020-09-01",
      "tgl_lulus": null,
      "ipk": 3.45,
      "total_credits_completed": 120,
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### Detail Mahasiswa
```http
GET /api/v1/profil/mahasiswa/{id}/
Authorization: Token <token>
```

#### Get Mahasiswa Dokumentasi
```http
GET /api/v1/profil/mahasiswa/{id}/dokumentasi/
Authorization: Token <token>
```

---

### Alumni (Read Only)

#### List Alumni
```http
GET /api/v1/profil/alumni/
Authorization: Token <token>
```

**Query Parameters:**
- `page` (int): Page number
- `program_studi` (int): Filter by program studi ID
- `angkatan` (int): Filter by angkatan
- `search` (string): Search in name, nim
- `ordering` (string): Order by field (default: -tgl_lulus)

#### Detail Alumni
```http
GET /api/v1/profil/alumni/{id}/
Authorization: Token <token>
```

#### Get Alumni Dokumentasi
```http
GET /api/v1/profil/alumni/{id}/dokumentasi/
Authorization: Token <token>
```

---

## Kegiatan Endpoints

### Penelitian Dosen

#### List Penelitian Dosen
```http
GET /api/v1/kegiatan/penelitian-dosen/
Authorization: Token <token>
```

**Query Parameters:**
- `page` (int): Page number
- `sumber_dana` (string): Filter by sumber dana
- `kesesuian_kompetensi_inti_ps` (bool): Filter by true/false
- `search` (string): Search in judul, bidang_ilmu, mitra name
- `ordering` (string): Order by field (default: -tanggal_mulai)

**Response (200 OK):**
```json
{
  "count": 15,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "judul": "Pengembangan Sistem Machine Learning untuk Prediksi Cuaca",
      "jenis": "Penelitian",
      "tanggal_mulai": "2024-01-15",
      "tanggal_selesai": "2024-12-31",
      "deskripsi": "Penelitian menggunakan algoritma ML untuk prediksi cuaca akurat",
      "mitra": 1,
      "mitra_detail": {
        "id": 1,
        "nama_mitra": "PT Telkom Indonesia",
        "jenis_mitra": "Industri"
      },
      "sumber_dana": "internal",
      "dana_total": "50000000.00",
      "bidang_ilmu": "Artificial Intelligence",
      "kesesuian_kompetensi_inti_ps": true,
      "dosen": [2, 3, 4],
      "dosen_names": ["Dr. Ahmad Wijaya", "Prof. Siti Nurhaliza", "Ir. Budi Hartono"],
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### Create Penelitian Dosen
```http
POST /api/v1/kegiatan/penelitian-dosen/
Authorization: Token <token>
Content-Type: application/json

{
  "judul": "Penelitian Terbaru",
  "tanggal_mulai": "2024-06-01",
  "tanggal_selesai": "2024-12-31",
  "deskripsi": "Deskripsi penelitian",
  "mitra": 1,
  "sumber_dana": "internal",
  "dana_total": "100000000",
  "bidang_ilmu": "Artificial Intelligence",
  "kesesuian_kompetensi_inti_ps": true,
  "dosen": [2, 3]
}
```

**Response (201 Created):** Same structure as list

#### Detail Penelitian Dosen
```http
GET /api/v1/kegiatan/penelitian-dosen/{id}/
Authorization: Token <token>
```

#### Update Penelitian Dosen
```http
PUT /api/v1/kegiatan/penelitian-dosen/{id}/
Authorization: Token <token>
Content-Type: application/json
```

#### Partial Update Penelitian Dosen
```http
PATCH /api/v1/kegiatan/penelitian-dosen/{id}/
Authorization: Token <token>
Content-Type: application/json
```

#### Delete Penelitian Dosen
```http
DELETE /api/v1/kegiatan/penelitian-dosen/{id}/
Authorization: Token <token>
```

#### Attach Dokumen ke Penelitian
Lampirkan dokumen sebagai bukti penelitian.

```http
POST /api/v1/kegiatan/penelitian-dosen/{id}/attach-dokumen/
Authorization: Token <token>
Content-Type: application/json

{
  "dokumen_id": 5,
  "deskripsi_link": "Laporan penelitian lengkap dan final"
}
```

**Response (200 OK):**
```json
{
  "status": "Dokumen berhasil ditambahkan"
}
```

#### Detach Dokumen dari Penelitian
Lepaskan dokumen dari penelitian.

```http
POST /api/v1/kegiatan/penelitian-dosen/{id}/detach-dokumen/
Authorization: Token <token>
Content-Type: application/json

{
  "dokumen_id": 5
}
```

**Response (200 OK):**
```json
{
  "status": "Dokumen berhasil dihapus"
}
```

#### Get Penelitian Dokumentasi
Get semua dokumen penelitian.

```http
GET /api/v1/kegiatan/penelitian-dosen/{id}/dokumentasi/
Authorization: Token <token>
```

**Response (200 OK):**
```json
{
  "kegiatan": {
    "id": 1,
    "judul": "Pengembangan Sistem Machine Learning",
    "jenis": "Penelitian"
  },
  "dokumen_count": 3,
  "dokumen_ids": [5, 6, 7]
}
```

---

### Pengabdian Dosen

#### List Pengabdian Dosen
```http
GET /api/v1/kegiatan/pengabdian-dosen/
Authorization: Token <token>
```

**Query Parameters:** Same as penelitian-dosen

#### Create Pengabdian Dosen
```http
POST /api/v1/kegiatan/pengabdian-dosen/
Authorization: Token <token>
Content-Type: application/json
```

#### Detail Pengabdian Dosen
```http
GET /api/v1/kegiatan/pengabdian-dosen/{id}/
Authorization: Token <token>
```

#### Update Pengabdian Dosen
```http
PUT /api/v1/kegiatan/pengabdian-dosen/{id}/
Authorization: Token <token>
Content-Type: application/json
```

#### Partial Update Pengabdian Dosen
```http
PATCH /api/v1/kegiatan/pengabdian-dosen/{id}/
Authorization: Token <token>
Content-Type: application/json
```

#### Delete Pengabdian Dosen
```http
DELETE /api/v1/kegiatan/pengabdian-dosen/{id}/
Authorization: Token <token>
```

#### Attach Dokumen ke Pengabdian
```http
POST /api/v1/kegiatan/pengabdian-dosen/{id}/attach-dokumen/
Authorization: Token <token>
Content-Type: application/json
```

#### Detach Dokumen dari Pengabdian
```http
POST /api/v1/kegiatan/pengabdian-dosen/{id}/detach-dokumen/
Authorization: Token <token>
Content-Type: application/json
```

#### Get Pengabdian Dokumentasi
```http
GET /api/v1/kegiatan/pengabdian-dosen/{id}/dokumentasi/
Authorization: Token <token>
```

---

### Kerjasama

#### List Kerjasama
```http
GET /api/v1/kegiatan/kerjasama/
Authorization: Token <token>
```

**Query Parameters:**
- `page` (int): Page number
- `search` (string): Search in nama_mitra, judul_kegiatan
- `ordering` (string): Order by field (default: nama_mitra)

**Response (200 OK):**
```json
{
  "count": 8,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "nama_mitra": "PT Telkom Indonesia",
      "judul_kegiatan": "Kolaborasi Riset Teknologi 5G",
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### Create Kerjasama
```http
POST /api/v1/kegiatan/kerjasama/
Authorization: Token <token>
Content-Type: application/json

{
  "nama_mitra": "Universitas Diponegoro",
  "judul_kegiatan": "Program Pertukaran Mahasiswa"
}
```

**Response (201 Created):** Same structure as list

#### Detail Kerjasama
```http
GET /api/v1/kegiatan/kerjasama/{id}/
Authorization: Token <token>
```

#### Update Kerjasama
```http
PUT /api/v1/kegiatan/kerjasama/{id}/
Authorization: Token <token>
Content-Type: application/json
```

#### Partial Update Kerjasama
```http
PATCH /api/v1/kegiatan/kerjasama/{id}/
Authorization: Token <token>
Content-Type: application/json
```

#### Delete Kerjasama
```http
DELETE /api/v1/kegiatan/kerjasama/{id}/
Authorization: Token <token>
```

#### Attach Dokumen ke Kerjasama
```http
POST /api/v1/kegiatan/kerjasama/{id}/attach-dokumen/
Authorization: Token <token>
Content-Type: application/json

{
  "dokumen_id": 8,
  "deskripsi_link": "Kontrak kerjasama resmi"
}
```

**Response (200 OK):**
```json
{
  "status": "Dokumen berhasil ditambahkan"
}
```

#### Get Kerjasama Dokumentasi
```http
GET /api/v1/kegiatan/kerjasama/{id}/dokumentasi/
Authorization: Token <token>
```

---

## Documentation

### Swagger UI
Interactive API documentation dengan try-it-out feature.

```http
GET /api/docs/
```

Buka di browser: `http://localhost:8000/api/docs/`

### OpenAPI Schema
Machine-readable API schema dalam format OpenAPI 3.0.

```http
GET /api/schema/
```

---

## Query Parameters

### Pagination
Semua list endpoints mendukung pagination dengan default 20 items per page.

```
?page=1           # Page number (default: 1)
```

**Response includes:**
```json
{
  "count": 100,      // Total items
  "next": "...",     // URL ke page berikutnya
  "previous": null,  // URL ke page sebelumnya
  "results": [...]   // Data items
}
```

### Filtering
Filter berdasarkan field tertentu.

```
?status_peringkat=Akreditasi
?jenis_mitra=Industri
?angkatan=2020
?program_studi=1
```

### Searching
Full-text search di multiple fields.

```
?search=penelitian
?search=dosen+name
?search=PT+Telkom
```

### Ordering
Sort hasil berdasarkan field.

```
?ordering=nama_ps           // Ascending
?ordering=-created_at       // Descending
?ordering=tanggal_mulai,-dana_total  // Multiple fields
```

### Combining Parameters
```
?page=2&search=penelitian&ordering=-tanggal_mulai&status_peringkat=Akreditasi
```

---

## Request/Response Examples

### Example 1: Login dan Get Token
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "password123"
  }'
```

**Response:**
```json
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com"
  }
}
```

### Example 2: Get Dosen List dengan Filter
```bash
curl -X GET "http://localhost:8000/api/v1/profil/dosen/?program_studi=1&search=ahmad&ordering=name" \
  -H "Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
```

### Example 3: Create Penelitian
```bash
curl -X POST http://localhost:8000/api/v1/kegiatan/penelitian-dosen/ \
  -H "Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b" \
  -H "Content-Type: application/json" \
  -d '{
    "judul": "Penelitian Terbaru",
    "tanggal_mulai": "2024-06-01",
    "tanggal_selesai": "2024-12-31",
    "deskripsi": "Deskripsi penelitian",
    "mitra": 1,
    "sumber_dana": "internal",
    "dana_total": "100000000",
    "bidang_ilmu": "Artificial Intelligence",
    "kesesuian_kompetensi_inti_ps": true,
    "dosen": [2, 3]
  }'
```

### Example 4: Attach Dokumen
```bash
curl -X POST http://localhost:8000/api/v1/kegiatan/penelitian-dosen/1/attach-dokumen/ \
  -H "Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b" \
  -H "Content-Type: application/json" \
  -d '{
    "dokumen_id": 5,
    "deskripsi_link": "Laporan penelitian lengkap"
  }'
```

### Example 5: Get Dokumentasi
```bash
curl -X GET http://localhost:8000/api/v1/profil/dosen/2/dokumentasi/ \
  -H "Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
```

---

## Error Handling

### Common HTTP Status Codes

| Status | Description |
|--------|-------------|
| `200` | OK - Request successful |
| `201` | Created - Resource created successfully |
| `204` | No Content - Successful DELETE |
| `400` | Bad Request - Invalid input |
| `401` | Unauthorized - Invalid/missing token |
| `403` | Forbidden - User doesn't have permission |
| `404` | Not Found - Resource not found |
| `429` | Too Many Requests - Rate limit exceeded |
| `500` | Internal Server Error - Server error |

### Error Response Format
```json
{
  "detail": "Error message here"
}
```

or

```json
{
  "field_name": ["Error message"]
}
```

### Example Error Responses

**401 Unauthorized:**
```json
{
  "detail": "Invalid token."
}
```

**404 Not Found:**
```json
{
  "detail": "Not found."
}
```

**400 Bad Request:**
```json
{
  "nama_mitra": ["This field is required."],
  "judul_kegiatan": ["This field is required."]
}
```

---

## Pagination

### Default Behavior
- **Page Size:** 20 items per page
- **First Page:** `?page=1`

### Example Paginated Response
```json
{
  "count": 150,
  "next": "http://localhost:8000/api/v1/profil/dosen/?page=2",
  "previous": null,
  "results": [
    { "id": 1, ... },
    { "id": 2, ... },
    ...
  ]
}
```

### Navigation
- **Next Page:** Use `next` URL
- **Previous Page:** Use `previous` URL
- **Specific Page:** Use `?page=N`

---

## Future Endpoints

### Coming Soon (Phase 3)

#### Luaran App (~20 endpoints)
- PublikasiDosen (CRUD + dokumentasi)
- Publikasi (Read-only proxy)
- Paten (Read-only proxy)
- HKI (Read-only proxy)

#### Sarpras App (~20 endpoints)
- Sarpras (CRUD + dokumentasi)
- FasilitasAkademik (Read-only proxy)
- MediaPembelajaran (Read-only proxy)
- FasilitasNonAkademik (Read-only proxy)

#### SPMI App (~15 endpoints)
- DokumenSPMI (CRUD + dokumentasi)
- BukuSPMI (Read-only proxy)
- PelaksanaanSPMI (CRUD + dokumentasi)

#### Dokumen App (~25 endpoints)
- Dokumen (CRUD)
- Evidence Models (CRUD)
  - EvidenceKegiatan
  - EvidencePublikasi
  - EvidenceKerjasama
  - EvidencePerson
  - EvidenceProgramStudi
  - EvidenceMitra
  - EvidenceSarpras
  - EvidenceDokumenSPMI

**Total endpoints akan mencapai ~141**

---

## Summary

### Current Status
- **Total Endpoints:** 61
- **Status:** Ready for Testing
- **Authentication:** ✅ Token-based
- **Documentation:** ✅ Swagger UI + OpenAPI
- **Features:** ✅ Pagination, Filtering, Search, Ordering

### Statistics

| Component | Count |
|-----------|-------|
| Auth Endpoints | 3 |
| Profil Endpoints | 29 |
| Kegiatan Endpoints | 27 |
| Documentation | 2 |
| **Total** | **61** |

---

## Support

For API documentation updates or issues, please check:
- Swagger UI: `http://localhost:8000/api/docs/`
- OpenAPI Schema: `http://localhost:8000/api/schema/`

Last Updated: 2026-06-30  
Version: 1.0.0
