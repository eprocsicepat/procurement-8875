# Procurement 8875

Aplikasi internal Procurement, Control Stock, dan IFM. Sumber aplikasi mengikuti 8875 V25.1. Worker produksi memakai HTTPS dan akses bersama yang terpisah dari komputer sumber. Data operasional dan kata sandi tidak disimpan di repositori ini.

## Operasional

- Worker memerlukan koneksi Neon melalui secret DATABASE_URL. Akses laporan dikunci sebelum konfigurasi dan inisialisasi data selesai.
- Simpan kata sandi, cadangan, workbook dan berkas migrasi di lokasi privat. Jangan sertakan berkas tersebut dalam commit, log build atau tiket.
- Gunakan menu Sumber Data untuk pratinjau, riwayat dan pemulihan SAP. Kelola revisi IFM melalui Data & Pembaruan.
- Cadangkan versi aktif sebelum mengubah sumber. Pada konflik, baca ulang revisi dan periksa pratinjau baru. Pemulihan kode dan data dilakukan secara terpisah.
