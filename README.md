# PRD Architect

**[Bismaajih](https://github.com/Bismaajih)** · Agent Skills · Markdown · Prompt · [MIT](LICENSE)

Ubah ide fitur menjadi PRD yang menjelaskan masalah pengguna, batas rilis, dan cara menguji setiap kebutuhan. Kamu juga bisa mengaudit PRD, menyatukan beberapa versi, atau menyusun tugas implementasi beserta dependensinya. Bahasa keluaran mengikuti permintaanmu.

## Pilih cara pakai

| Tempat kerja | Pakai ini | Cara memulai |
| --- | --- | --- |
| Chat biasa, termasuk ChatGPT, Claude, Gemini, DeepSeek, Grok atau model lokal | [Prompt pendek](portable/prompt.txt) | Salin isi file, tambahkan brief di bawahnya, kirim dalam satu pesan. |
| Chat yang menerima dokumen | [Panduan mandiri](portable/PRD-Architect.md) | Lampirkan file dan minta AI menggunakan panduan untuk brief kamu. Semua contoh dan templat ada di dalamnya. |
| Custom GPT atau Gem | [Prompt pendek](portable/prompt.txt) | Tempel di kolom Instructions. Bila tersedia, tambahkan panduan lengkap sebagai referensi dan uji di pratinjau. |
| Claude yang menyediakan unggahan skill | [Paket ZIP](portable/prd-architect.zip) | Unduh file ZIP ini, unggah sebagai skill, lalu aktifkan. Gunakan arsip paket, bukan unduhan seluruh repo. |
| Codex, Claude Code, OpenCode, Gemini CLI, Copilot dan editor dengan Agent Skills | [Folder paket](skills/prd-architect) | Ikuti instalasi lokal di bawah. |

[Contoh hasil](skills/prd-architect/references/example.md) · [Cara kerja](skills/prd-architect/SKILL.md) · [Pengujian](docs/testing.md)

## Contoh pertama

Setelah menempel prompt atau memasang skill, coba permintaan berikut.

> Gunakan PRD Architect. Buat PRD singkat fitur reservasi ruang rapat untuk enam ruangan. Setiap sesi 30 menit. Cegah pemesanan ganda. Integrasi kalender ditunda. Buat daftar task dan periksa hubungan kebutuhan, uji, dan task. Tandai asumsi.

Untuk memulai dari ide mentah, tambahkan “Tanyakan satu keputusan terpenting dulu.” Untuk langsung mendapat draf, tambahkan “Jangan tanya dulu. Tandai keputusan yang belum tersedia.”

| Tugas | Contoh arahan |
| --- | --- |
| Review | Audit PRD ini. Urutkan masalah menurut dampak, kutip ID, lalu sarankan uji. Jangan edit dokumennya. |
| Konsolidasi | Gabungkan draf A dan B. Pertahankan keputusan yang disetujui dan petakan ID lama untuk QA. |
| Perencanaan | Pecah PRD ini menjadi task kecil. Pisahkan pekerjaan yang terhambat, lalu cek dependensi melingkar. |

## Instalasi lokal

Jalankan dari root repo dengan Python 3.10+ jika ingin memakai installer tanpa dependensi tambahan. Untuk pengguna yang punya akses ke repo private ini, salinan lokal bisa diperoleh dengan `git clone https://github.com/Bismaajih/prd-architect.git`.

```sh
python tools/install.py shared claude --dry-run
python tools/install.py shared claude
```

Perintah tersebut menyiapkan dua lokasi global. Jalankan hanya `shared` atau `claude` bila satu lokasi cukup. Buka sesi baru setelah pemasangan. Installer mengecek semua tujuan sebelum menulis, melewati versi yang identik, dan berhenti bila menemukan versi berbeda. Pembaruan repo tidak mengubah salinan terpasang secara otomatis.

| Target | Lokasi pengguna | Lokasi proyek |
| --- | --- | --- |
| `shared` | `~/.agents/skills` | `.agents/skills` |
| `claude` | `~/.claude/skills` | `.claude/skills` |
| `gemini` | `~/.gemini/skills` | `.gemini/skills` |
| `copilot` | `~/.copilot/skills` | `.github/skills` |
| `opencode` | `~/.config/opencode/skills` | `.opencode/skills` |

Utamakan `shared` untuk aplikasi yang mengenali direktori bersama. Pilih direktori khusus aplikasi hanya bila perlu. Untuk memasang di satu proyek atau folder khusus, ganti contoh path ini dengan lokasi milikmu.

```sh
python tools/install.py shared --project "/path/to/project"
python tools/install.py --dest "/path/to/other/skills"
```

Tanpa Python, salin folder `skills/prd-architect` lengkap ke folder skill aplikasi. Pastikan susunan akhirnya `skills/prd-architect/SKILL.md`. Periksa salinan yang sudah ada sebelum menggantinya.

### Agent lain dengan CLI skills

Jika menggunakan Node.js yang sesuai, jalankan dari root repo. Contoh pertama hanya melihat paket. Contoh kedua memasang ke target yang disebutkan. Sesuaikan nama target dengan [daftar agent CLI](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/agents.md). Pilih salah satu jalur instalasi agar tidak membuat salinan ganda.

```sh
npx skills@1.12.2 add . --list
npx skills@1.12.2 add . --skill prd-architect --global --agent cursor gemini-cli --copy
```

CLI pihak ketiga ini opsional. Perhatikan [pengaturan telemetri](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/troubleshooting.md) saat menggunakan repo private. Gunakan installer Python untuk instalasi lokal tanpa akses jaringan.

### Pemanggilan

- **Codex** — `$prd-architect Buat PRD untuk fitur favorit.`
- **Claude Code** — `/prd-architect Audit PRD ini dan jelaskan gap-nya.`
- **OpenCode, Gemini CLI dan Copilot** — minta agent memakai skill `prd-architect` untuk tugas yang diinginkan. Pemilihan otomatis dan daftar perintah bergantung pada klien.
- **Chat biasa** — tempel prompt atau lampirkan panduan pada percakapan yang sama. Nama skill saja belum memberi model akses ke file lokal.

## Pemeriksaan dan distribusi

Panduan dapat dipakai tanpa terminal. Jika kode proyek tidak tersedia, berikan cuplikan relevan. Jika Python tersedia, pemeriksa opsional dapat mengecek [format daftar dengan ID](skills/prd-architect/references/trace.md). Hasilnya hanya membuktikan struktur hubungan. Pengujian produk dan keputusan persetujuan tetap terpisah.

```sh
python skills/prd-architect/scripts/check_trace.py skills/prd-architect/references/example.md --handoff --json
python tools/build.py --check
python -B -m unittest discover -s tests -v
```

Setelah menyunting sumber di `skills/prd-architect`, jalankan `python tools/build.py` untuk membangun ulang panduan lengkap dan ZIP. Prompt pendek dirawat tersendiri agar tetap ringkas.

## Lisensi

PRD Architect menggunakan [Lisensi MIT](LICENSE). Hak cipta © 2026 Bismaajih.

Kamu boleh memakai, mengubah, dan mendistribusikan proyek ini, termasuk untuk keperluan komersial. Sertakan pemberitahuan hak cipta dan izin MIT dalam setiap salinan atau bagian substansial yang dibagikan. Jika membagikan prompt pendek secara terpisah, sertakan [salinan lisensi](portable/LICENSE).

## Dokumentasi platform

[Agent Skills](https://agentskills.io/specification) · [Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills) · [Claude Skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [OpenCode](https://opencode.ai/docs/skills/) · [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) · [GPT](https://help.openai.com/en/articles/8554397-creating-a-gpt) · [Gem](https://support.google.com/gemini/answer/15235603?hl=en)
