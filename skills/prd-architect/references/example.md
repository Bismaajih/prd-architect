# Contoh PRD dan rencana pengerjaan

Contoh fiktif. Aturan akses dan data di bawah berasal dari brief simulasi.

## Ekspor antrean dukungan

**Draf.** Koordinator giliran menyalin nomor tiket satu per satu untuk serah terima. Mereka perlu daftar tiket terbuka yang sesuai filter aktif. Saat ini, menurut brief, agen juga bisa membaca daftar tetapi tidak boleh mengekspor.

**Hasil yang dicari.** Kurangi waktu dari pemilihan filter hingga daftar siap diserahkan. Usulan pengukuran berupa median durasi per serah terima, dibandingkan sebelum dan sesudah uji coba menggunakan catatan pengamat. Durasi awal, target, dan periode pengamatan belum disepakati. Jangan masukkan isi tiket ke berkas.

**Batas rilis.** Satu antrean per ekspor. Seluruh hasil filter termasuk halaman berikutnya. Catatan tiket dan informasi pemohon tetap di luar ekspor.

- R1 [must] Koordinator dapat mengunduh CSV berisi satu kolom ticket_id untuk semua tiket terbuka yang cocok dengan filter saat ekspor diminta, tanpa duplikat. Jika tidak ada hasil, tampilkan pesan tanpa membuat berkas.
- R2 [must] Saat berkas diminta, periksa kembali peran. Tolak pengguna yang bukan koordinator tanpa mengirim data.
- R3 [later] Pengiriman otomatis ke email setiap akhir giliran.

## Kriteria penerimaan

- AC1 [R1] Dengan A dan B terbuka pada dua halaman yang cocok, C tertutup, dan D di luar filter, ekspor koordinator hanya berisi header ticket_id serta A dan B masing-masing sekali.
- AC2 [R1] Saat filter tidak menghasilkan tiket terbuka, koordinator melihat pesan “Tidak ada tiket” dan tidak menerima unduhan.
- AC3 [R2] Agen yang meminta berkas secara langsung menerima penolakan tanpa baris tiket.
- AC4 [R2] Koordinator yang diturunkan menjadi agen setelah membuka daftar tetapi sebelum meminta berkas menerima penolakan yang sama.

**Risiko.** Daftar yang berubah saat pengguna berpindah halaman bisa menggandakan tiket. Uji dengan satu tiket yang berpindah halaman dan pastikan ID hanya muncul sekali. Perlu keputusan terpisah tentang batas ukuran ekspor sebelum peluncuran skala besar.

## Rencana usulan

- T1 [AC3,AC4] [after=-] Periksa akses saat permintaan ekspor dan buktikan kedua jalur penolakan tidak mengirim isi tiket.
- T2 [AC1,AC2] [after=T1] Sediakan ekspor untuk koordinator dan uji isi berkas lintas halaman serta pesan hasil kosong.

Belum ada implementasi, persetujuan, atau pengujian produk.
