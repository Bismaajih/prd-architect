# PRD Architect

**[Bismaajih](https://github.com/Bismaajih)** · Skill untuk Codex

PRD Architect membantu mengubah ide fitur menjadi kebutuhan produk yang bisa diuji. Mulai dari catatan singkat, gabungkan beberapa versi PRD, atau periksa apakah setiap kebutuhan sudah punya kriteria penerimaan dan tugas yang jelas.

[Panduan skill](skills/prd-architect/SKILL.md) · [Contoh PRD](skills/prd-architect/references/example.md) · [Pengujian](docs/testing.md)

## Mulai di Codex

Setelah terpasang, panggil `$prd-architect` dengan tujuan, konteks yang tersedia, dan format yang kamu butuhkan. Bahasa keluaran mengikuti permintaan.

| Tujuan | Contoh permintaan |
| --- | --- |
| Menggali ide | `$prd-architect Bantu gali masalah serah terima tiket. Tanyakan satu keputusan paling penting dulu.` |
| Menulis draf | `$prd-architect Buat PRD singkat ekspor antrean tiket. Hanya koordinator boleh ekspor. Pakai template tim, tandai asumsi.` |
| Mengaudit | `$prd-architect Audit PRD ini terhadap kode yang tersedia. Tunjukkan konflik akses dan kriteria yang belum bisa diuji. Jangan edit file.` |
| Menggabungkan | `$prd-architect Gabungkan versi A dan B. Pertahankan ID untuk QA, bedakan usulan dan keputusan yang disetujui.` |
| Menyiapkan pengerjaan | `$prd-architect Pecah PRD ini jadi task beserta dependensi dan bukti selesai. Pakai format daftar dengan ID, lalu cek strukturnya.` |

Skill dapat digunakan dari percakapan tanpa akses ke repo proyek. Jika kode tersedia, skill dapat membandingkan klaim tentang sistem sekarang dengan sumbernya. Draf, persetujuan, implementasi, dan publikasi tiket adalah keputusan terpisah.

## Alur

```mermaid
flowchart TD
    Input[Brief, diskusi, atau dokumen] --> Goal{Tujuan}
    Goal -->|Ide| Ask[Periksa fakta dan celah penting]
    Ask --> Draft[Draf sesuai lingkup]
    Goal -->|Beberapa versi| Merge[Petakan ID dan konflik]
    Merge --> Draft
    Goal -->|Audit| Review[Periksa bukti, batas, dan skenario gagal]
    Draft --> Review
    Review --> Output[Draf atau temuan sesuai permintaan]
    Goal -->|Rencana| Check[Cek kebutuhan dan uji penerimaan]
    Output -->|Jika diminta| Check
    Check --> Tasks[Task terurut, hambatan, dan bukti selesai]
```

## Instalasi global

Folder yang dipasang hanya [skills/prd-architect](skills/prd-architect). Skill inti berupa Markdown dan metadata UI. Pemeriksa opsional membutuhkan Python 3.10+ dengan pustaka standar.

Untuk instalasi pertama di Windows, gunakan akun Git yang memiliki akses baca repo private ini. Perintah berikut memakai installer bawaan Codex.

```powershell
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
python "$codexHome/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo Bismaajih/prd-architect --path skills/prd-architect --ref main --method git
```

Alternatif untuk salinan lokal atau sistem lain, salin folder paket ke direktori `skills` di bawah `CODEX_HOME` atau `~/.codex`. Jika tujuan sudah ada, bandingkan isinya sebelum memperbarui. Instalasi berupa salinan mandiri. Perubahan di repo tidak memperbarui salinan global secara otomatis.

## Pemeriksaan opsional

Dari root repo, jalankan contoh berikut.

```sh
python skills/prd-architect/scripts/check_trace.py skills/prd-architect/references/example.md --handoff --json
python -B -m unittest discover -s tests -v
```

Contoh memiliki dua kebutuhan rilis, satu ide tertunda, empat uji penerimaan, dan dua task. Urutan dependensinya T1 lalu T2. [Format daftar dengan ID](skills/prd-architect/references/trace.md) bersifat opsional. Untuk format lain, skill memeriksa isi dokumen secara langsung.

Pemeriksa hanya menilai struktur hubungan dan tidak mengubah file. Kelulusan pemeriksaan belum membuktikan kebenaran aturan produk, hasil pengujian aplikasi atau persetujuan pemangku kepentingan.
