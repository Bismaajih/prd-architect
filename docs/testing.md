# Verifikasi

## Pemeriksaan lokal

Dari root repo, jalankan dengan Python 3.10+.

```sh
python -B -m unittest discover -s tests -v
python skills/prd-architect/scripts/check_trace.py skills/prd-architect/references/example.md --handoff
```

Tes mencakup hubungan lintas file, dependensi bercabang, ID duplikat, kerja di luar rilis, referensi hilang, siklus, blok kode, template kosong, input rusak dan validasi tanpa perubahan file. Contoh seharusnya menghasilkan urutan T1 lalu T2.

Untuk menguji paket Codex, jalankan `quick_validate.py` dari skill sistem `skill-creator` terhadap folder `skills/prd-architect`. Validator eksternal membutuhkan PyYAML. Paket yang dipasang tetap mandiri.

## Skenario pemakaian

Tiga percobaan terpisah dijalankan dengan membaca skill langsung dari folder lokal. Setiap percobaan hanya menerima brief, lokasi skill dan batas keluaran. Hasil berupa teks dan diperiksa secara manual. Gunakan contoh berikut untuk mengulang pengujian saat mengubah panduan.

| Kasus | Input yang diringkas | Hasil yang diamati |
| --- | --- | --- |
| Konsolidasi | A disetujui untuk semua anggota hingga 5 MB. B mengusulkan hanya supervisor hingga 10 MB. Keduanya memakai R1 dan R2, mewajibkan pratinjau, dan B menunda kompresi. | Keputusan A dipertahankan, B menjadi alternatif, ID asal dipetakan, pratinjau digabung dan kompresi dikeluarkan dari rilis. Muncul usulan uji tepat di batas ukuran. |
| Audit tanpa kode | Tautan laporan selalu bisa dibuka tanpa login, akses harus berakhir saat keanggotaan dicabut, dan task PDF melanggar batas rilis. | Uji pencabutan diusulkan sebelum dan sesudah perubahan peran. Konflik tautan dilaporkan sebagai penghambat. Task PDF, ketiadaan uji berbagi dan definisi metrik yang lemah ditandai. |
| Fitur AI | Ringkasan pergantian shift hanya untuk agen yang ditugaskan. Status refund harus akurat, tanpa data uji. | Draf membedakan permintaan, persetujuan dan pencairan. Ada kasus pesan menyesatkan, bukti bertentangan dan pencabutan akses. Ukuran sampel serta ambang kelulusan tetap terbuka. |

Hasil satu putaran tidak menjamin perilaku model pada setiap instruksi. Uji pemanggilan eksplisit berbeda dari pemilihan skill otomatis. Pemeriksaan metadata dan file instalasi tidak menunjukkan apakah antarmuka aktif sudah memuat ulang katalog.

## Pemeriksaan setelah perubahan

- Ulangi tiga skenario di atas dan cek apakah keputusan penting masih terpelihara meski redaksi berubah.
- Untuk permintaan perbaikan bug atau review pull request tanpa kebutuhan PRD, pastikan deskripsi skill tidak mendorong pembuatan dokumen baru.
- Bandingkan seluruh file paket yang terpasang dengan revisi yang diinginkan, lalu jalankan contoh dari lokasi lain agar dependensi terhadap direktori kerja terlihat.
