# Florence Chat By Den Zidans — Windows tanpa Docker

1. Instal Python 3.12 64-bit dari https://www.python.org/downloads/ (sertakan Python Launcher / py).
2. Jika sebelumnya menggunakan Docker, hentikan container lama dengan `docker compose stop` di folder lama. Jangan gunakan `down -v`.
3. Ekstrak ZIP. Untuk migrasi, salin folder data dan .env lama ke folder Florence baru ketika server lama sudah berhenti. Backup dahulu. Jika .env berisi path Linux /app atau hostname container, sesuaikan untuk Windows. ChromaDB lama yang ada di volume Docker tidak otomatis bermigrasi.
4. Klik dua kali start.bat. Internet diperlukan saat pemasangan dependency pertama. Launcher membuat venv-native, memasang dependency, menyiapkan database dan admin. Instalasi dilewati pada peluncuran berikutnya jika requirements tidak berubah.
5. Buka http://localhost:7000. Akun baru: admin / admin123. Akun lama tidak direset. Ganti password default sebelum penggunaan bersama.
6. Atur provider AI melalui Settings. API provider membutuhkan koneksi dan kredensial sendiri. Ollama lokal gunakan http://localhost:11434/v1 bila sudah terpasang.
7. Hentikan server dengan Ctrl+C. Jalankan lagi dengan start.bat. Jika dependency bermasalah, jalankan `start.bat --repair` dari CMD.

## Layanan tambahan
- ChromaDB menggunakan penyimpanan lokal data/chroma secara default, tanpa server terpisah. Untuk server eksternal, set FLORENCE_CHROMA_MODE=http dan CHROMADB_HOST/PORT di .env.
- SearXNG dan ntfy tidak dijalankan oleh launcher. Gunakan endpoint yang sudah tersedia atau pilih provider pencarian lain (misalnya DuckDuckGo jika tersedia di Settings). Paket ddgs sudah disertakan.
- Pembacaan Office melalui markitdown disertakan. Real-ESRGAN, speech lokal dan PDF form-filling tidak dipasang otomatis. Fitur shell/Cookbook tertentu memerlukan Git for Windows; fitur Linux khusus tidak dijamin bekerja native.
- Server hanya bind 127.0.0.1 untuk keamanan. APP_PORT di .env mengubah port. File Docker lama tetap tersedia sebagai alternatif, bukan syarat.
- Versi ini berbasis Florence-Retry-Attachment-Fix, bukan cabang Google Login.
- Pengujian Windows nyata dan instalasi paket belum dilakukan; jika pip atau server gagal, simpan log terminal untuk diagnosis.
