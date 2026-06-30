
# API Contract: LKPS & SPMI Backend

Dokumen ini mendefinisikan kontrak data untuk pertukaran informasi antara Django REST Framework dan React App.

## 1. General Endpoint Structure

Semua request API menggunakan prefix `/api/v1/`.

* **GET /api/v1/views/{view_name}/:** Mengambil data hasil agregasi/join berdasarkan *view* yang ditentukan.
* **GET /api/v1/metadata/views/:** Mengambil daftar *view* yang tersedia dan kriteria filter yang diperlukan masing-masing *view*.
* **POST /api/v1/records/{table_name}/:** Melakukan manipulasi (Create/Update/Delete) pada tabel basis data.

---

## 2. Dynamic View Metadata

Agar React dapat membangun UI secara dinamis (dropdown, tabel, dan filter), backend menyediakan metadata untuk setiap *view*.

**Endpoint:** `GET /api/v1/metadata/views/`
**Response:**

```json
[
  {
    "view_name": "v_spmi_audit_open_issues",
    "display_name": "Open Audit Issues",
    "required_filters": ["program_studi_id", "tahun_akademik"],
    "columns": [
      {"key": "nomor_audit", "label": "No. Audit", "type": "string"},
      {"key": "tingkat_keparahan", "label": "Severity", "type": "badge"},
      {"key": "urgency", "label": "Status", "type": "status_indicator"}
    ]
  }
]

```

---

## 3. Data Consumption Pattern (Dynamic Tables)

Untuk setiap data yang diambil dari *view*, backend harus mengirimkan respons standar yang memungkinkan React melakukan *looping* kolom secara otomatis.

**Endpoint:** `GET /api/v1/views/alumni_employment/?program_studi_id=1&tahun=2026`
**Response:**

```json
{
  "view_name": "alumni_employment",
  "count": 120,
  "filters": { "program_studi_id": 1, "tahun": 2026 },
  "results": [
    {
      "id": 101,
      "name": "Budi Santoso",
      "job_title": "Backend Engineer",
      "workplace_name": "PT Tech Indonesia",
      "job_relevance": "Sangat Relevan"
    }
  ]
}

```

---

## 4. Record Modification (Write Operations)

Karena perubahan data dilakukan pada *tabel utama*, bukan *view*, frontend harus mengirimkan request ke endpoint tabel.

**Endpoint:** `POST /api/v1/records/{table_name}/`
**Example Payload (Input Prestasi):**

```json
{
  "mahasiswa_id": 55,
  "judul_kompetisi": "Lomba Hackathon Nasional",
  "jenis_prestasi": "Akademik",
  "tingkat_kompetisi": "Nasional",
  "kategori_prestasi": "Juara 1"
}

```

---

## 5. Implementation Notes for Frontend

Untuk menjaga aplikasi tetap konsisten:

1. **Dynamic Rendering:** Gunakan `column_key` dari metadata untuk men-generate tag `<th>` atau cell data pada tabel React.
2. **Filter State:** Simpan `required_filters` dalam *state* global. Jika kriteria belum lengkap (misal: dropdown PS belum dipilih), backend akan mengembalikan `400 Bad Request` atau `200 []`.
3. **Error Handling:**
* Jika `view_name` tidak terdaftar di `metadata`, kembalikan `404`.
* Jika kriteria filter kurang, kembalikan `422 Unprocessable Entity` dengan pesan kriteria apa saja yang dibutuhkan.


4. **Agregasi:** Tabel di UI harus secara otomatis menangani `SUM`, `COUNT`, atau `AVERAGE` yang dikirim dari *view* (seperti pada `v_spmi_dokumen_by_tahap`).

---

### Tips Pengembangan React:

* **Axios Interceptors:** Gunakan untuk menyisipkan token JWT secara otomatis pada setiap request.
* **React Query (TanStack Query):** Sangat disarankan untuk memanggil endpoint `views` guna menangani *caching* dan *loading state* secara efisien, mengingat data dari *view* seringkali bersifat *read-only* dan perlu di-refresh setelah ada aksi `POST` ke tabel.

