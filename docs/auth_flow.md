# Alur Autentikasi (Login)

Singkat: Client mengirim credentials ke /login/, menerima access & refresh token, lalu menyimpan token di localStorage atau HttpOnly Cookie; access dipakai untuk panggil API dan refresh dipakai untuk dapatkan access baru ketika expired.

Berikut penjelasan singkat alur login modern menggunakan access token (JWT) dan refresh token.

1. Client mengirim credentials ke endpoint /login/ (POST)
	- Request body: { "username": "...", "password": "..." }
	- Server memverifikasi credentials.

2. Server merespon dengan access token dan refresh token
	- Contoh respons: { "access": "<access_jwt>", "refresh": "<refresh_jwt>" }
	- Access token: masa berlaku pendek (mis. 5–15 menit) untuk akses API.
	- Refresh token: masa berlaku lebih panjang untuk mendapatkan access baru.

3. Penyimpanan token di client (pilih salah satu pendekatan):
	- LocalStorage
	  - Kelebihan: mudah diakses dari JavaScript.
	  - Kekurangan: rentan terhadap XSS.
	- HttpOnly, Secure Cookie
	  - Disarankan untuk keamanan: cookie dengan flag HttpOnly & Secure dan SameSite=strict/lax.
	  - Mengurangi risiko XSS, tapi perlu mitigasi CSRF (gunakan SameSite atau token CSRF).

4. Menggunakan access token untuk memanggil API yang dilindungi
	- Sertakan header: Authorization: Bearer <access_jwt>
	- Jika access expired, lakukan refresh.

5. Refresh token flow
	- Endpoint: POST /token/refresh/ dengan body { "refresh": "<refresh_jwt>" }
	- Server mengembalikan access token baru (dan opsional refresh baru).
	- Jika refresh token invalid/expired -> minta user login ulang.

6. Logout
	- Hapus token di client (hapus dari localStorage atau hapus cookie server-side).
	- Opsional: server dapat mencatat/blacklist refresh token sehingga tidak bisa dipakai lagi.

7. Pertimbangan keamanan
	- Gunakan HTTPS selalu.
	- Simpan refresh token di HttpOnly cookie jika memungkinkan.
	- Terapkan proteksi terhadap XSS dan CSRF.
	- Batasi masa berlaku token dan gunakan rotating refresh tokens bila perlu.

Contoh singkat implementasi endpoints:

- POST /login/       -> verifikasi credentials -> kembalikan { access, refresh }
- POST /token/refresh/ -> verifikasi refresh -> kembalikan { access }
- POST /logout/      -> invalidasi refresh token (optional)

``` 
