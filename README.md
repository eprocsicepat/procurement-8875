# Procurement 8875

Aplikasi internal Procurement, Control Stock, dan IFM. Sumber aplikasi mengikuti 8875 V25.1. Worker produksi memakai HTTPS dan akses bersama yang terpisah dari komputer sumber. Data operasional dan kata sandi tidak disimpan di repositori ini.

## Operasional

- Worker memerlukan koneksi Neon melalui secret DATABASE_URL. Akses laporan dikunci sebelum konfigurasi dan inisialisasi data selesai.
- Simpan kata sandi, cadangan, workbook dan berkas migrasi di lokasi privat. Jangan sertakan berkas tersebut dalam commit, log build atau tiket.
- Gunakan menu Sumber Data untuk pratinjau, riwayat dan pemulihan SAP. Kelola revisi IFM melalui Data & Pembaruan.
- Cadangkan versi aktif sebelum mengubah sumber. Pada konflik, baca ulang revisi dan periksa pratinjau baru. Pemulihan kode dan data dilakukan secara terpisah.

## Dash 8875.18

Berkas `worker.js` di akar repositori adalah modul yang diunggah untuk Dash 8875.18. Modul ini sudah memuat aset antarmuka. Tanggal kompatibilitas Cloudflare mengikuti paket produksi, 20 Desember 2026.

SHA-256 `worker.js` untuk versi ini

    c04ab070bc65acdeed513f434d57a739f4ea8802857e361cdcb035f05404d44b

Periksa dengan `Get-FileHash -Algorithm SHA256 worker.js` di PowerShell atau `sha256sum worker.js` di Linux. Gunakan `node --check worker.js` untuk memeriksa sintaks tanpa menjalankan Worker.

Skrip Python untuk versi 8875.4 hingga 8875.9 merupakan arsip. Skrip tersebut membutuhkan sumber lama pada commit `37f569a`. Jangan jalankan skrip lama untuk membangun 8875.18.

Pembaruan repositori ini tidak memerlukan migrasi database. Pertahankan secret dan konfigurasi akses di Cloudflare. Periksa versi yang aktif sebelum melakukan rilis berikutnya.
