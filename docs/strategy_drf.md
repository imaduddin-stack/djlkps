### Strategi Implementasi di Django DRF

Agar React Anda bisa memanggil `view` secara dinamis tanpa harus membuat *endpoint* manual untuk setiap *view* (yang akan sangat melelahkan), gunakan teknik **Dynamic Viewset**.

#### 1. Konfigurasi `urls.py`

Buat *route* yang menerima parameter nama *view*.

```python
# urls.py
from django.urls import path
from .views import DynamicViewAPIView

urlpatterns = [
    path('views/<str:view_name>/', DynamicViewAPIView.as_view(), name='dynamic-view'),
]

```

#### 2. Implementasi `DynamicViewAPIView`

Di sisi backend, Anda akan memetakan nama *view* dari request ke *model/view* yang ada di database.

```python
# views.py
from django.db import connection
from rest_framework.views import APIView
from rest_framework.response import Response

class DynamicViewAPIView(APIView):
    def get(self, request, view_name):
        # 1. Validasi: Pastikan view_name ada dalam daftar yang diizinkan
        allowed_views = ['v_spmi_dokumen_by_tahap', 'alumni_employment', 'prestasi_summary']
        if view_name not in allowed_views:
            return Response({"error": "View tidak ditemukan"}, status=404)
        
        # 2. Ambil parameter filter dari query params (contoh: ?program_studi_id=1)
        ps_id = request.query_params.get('program_studi_id')
        
        # 3. Eksekusi query dinamis
        query = f"SELECT * FROM {view_name}"
        params = []
        
        if ps_id:
            query += " WHERE program_studi_id = %s"
            params.append(ps_id)
            
        with connection.cursor() as cursor:
            cursor.execute(query, params)
            columns = [col[0] for col in cursor.description]
            data = [dict(zip(columns, row)) for row in cursor.fetchall()]
            
        return Response({
            "view_name": view_name,
            "results": data
        })

```

### Tips Tambahan untuk React App Anda

Untuk mengonsumsi data ini di React, saya sarankan menggunakan **Custom Hook** agar kode frontend Anda bersih dan *reusable*:

1. **Gunakan `useQuery` (TanStack Query):** Buat satu `hook` bernama `useDynamicView(viewName, filters)`.
2. **Mapping Komponen Tabel:** Buat komponen `DynamicTable` yang menerima `data` (array of objects). Karena kolom bisa berubah-ubah, gunakan `Object.keys(data[0])` untuk men-generate header tabel secara otomatis.
3. **Loading State:** Jangan lupa untuk memberikan indikator *loading* (skeleton loader) karena proses `JOIN` antar tabel dalam *view* yang kompleks mungkin membutuhkan waktu beberapa milidetik.

Dengan struktur ini, setiap kali Anda menambah *view* baru di file SQL Anda, Anda hanya perlu menambahkannya ke list `allowed_views` di backend, dan UI React akan langsung bisa menampilkan data tersebut tanpa perubahan kode frontend yang berarti.

