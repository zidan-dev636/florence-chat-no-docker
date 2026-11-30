# Perbaikan port Windows Docker

Port 8080 yang bermasalah adalah SearXNG, bukan dashboard Florence. Ketiga konfigurasi Compose kini menggunakan jaringan internal Docker saja untuk SearXNG. Dashboard tetap di http://localhost:7000 (kecuali APP_PORT diubah).

1. Di folder lama: `docker compose down` (jangan gunakan -v).
2. Backup data dan .env. Salin ketiga docker-compose*.yml utama dari versi baru ke folder lama agar data, konfigurasi dan nama proyek tetap sama.
3. Jalankan `docker compose up -d --build` dan `docker compose ps`.
4. Buka http://localhost:7000.

Opsional jika ingin membuka SearXNG langsung dari browser: `docker compose -f docker-compose.yml -f docker-compose.searxng-host.yml up -d` lalu buka http://localhost:8090. Port opsional dapat diubah lewat SEARXNG_HOST_PORT di .env. Untuk GPU, ganti nama file Compose utama dengan varian yang digunakan.

Validasi: YAML dan integritas ZIP diperiksa; Docker Desktop Windows belum diuji langsung.
