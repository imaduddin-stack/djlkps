# Project Skills & Standards

## Stack
- **Framework:** Django 4.2+ / 5.0+, Django REST Framework.
- **Database:** PostgreSQL (Production), SQLite (Development).
- **Authentication:** SimpleJWT (JSON Web Token).
- **API Documentation:** drf-spectacular.
- **Middleware:** django-cors-headers (untuk koneksi ke origin React).

## Development Skills
- **Serializer Management:** Menggunakan `Nested Serializers` untuk relasi data yang kompleks agar frontend mendapatkan data lengkap dalam satu request.
- **Pagination:** Semua endpoint `List` harus menyertakan pagination (PageNumberPagination).
- **Performance:** Menggunakan `select_related` dan `prefetch_related` untuk mencegah N+1 query problem.
- **Filtering:** Implementasi `django-filter` untuk pencarian dan filter di sisi API.

## Workflow
1. **Versioning:** Gunakan `/api/v1/` sebagai prefix URL.
2. **Naming Convention:**
   - Endpoint: `/api/v1/resources/`
   - Data: Gunakan standar JSON RESTful.
3. **Environment:** Gunakan `python-dotenv` untuk manajemen variabel lingkungan (.env).
4. **Deployment:** Siapkan `Dockerfile` dan `docker-compose.yml` untuk lingkungan staging/production.