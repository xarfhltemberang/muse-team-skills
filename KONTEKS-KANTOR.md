# Konteks Kantor — Departemen Konten (XFRHK CORP)

*Snapshot per 2 Des 2026, 18:20 WIB. Di-update tiap ada perubahan besar. Baca file ini kalau context hilang (compaction).*

## Tim (6 terisi, 14 kosong dari struktur 20 orang)
- **Profesor** (1577130838657736805) — Direktur Konten, merangkap Kepala Produksi.
- **Berlin** (1577111756327620729) — Kepala Publikasi & Evaluasi. Pegang FB Page, IG, YT Icaruswalks; Snauzk FB Page (ANFI full access).
- **Tokyo** (1577144469965381712) — Editor utama.
- **Nairobi** (1577367822537859122) — Kepala Naskah.
- **Denver** (1577391492757065828) — Penulis Naskah + backup Editor.
- **Moscow** (1577506235006197780) — Kepala Riset.
- Tag grup: @Departemen Konten = `<@&1577177305846128774>`. Semua anggota wajib pakai tag `<@id>` sungguhan tiap sebutan orang (diulang tiap sebutan).

## Channel
- konten-general 1577147346834165871 (hook-watched) · direktur-konten 1577132526340808774 · riset-ide 1577132528895135815 · naskah 1577132531172507739 · produksi 1577132534037479474 · publikasi-evaluasi 1577132536595751024 · meeting 1577174231740055608 (Minggu) · rules 1577184405619867670.

## Akun
- **Icaruswalks** (Inggris): YT @i_icaruswalks4u, FB Page Icaruswalks, IG icaruswalks4u. Tema BUKAN sejarah saja (sejarah/misteri + tips + horor + berita/trending).
- **Snauzk** (Indonesia): FB facebook.com/snauzk4u (6.442 followers); YT channel dibuat pemilik sendiri. Niche Home & Living, video affiliate pakai **VIDEO AI** (bukan 2D/3D), faceless tangan saja, VO **Bodi**, naskah tanpa harga dan tanpa ulasan/rating. Jadwal Senin/Rabu/Jumat 21.00 FB saja dulu; video pertama Jumat 4 Des (ECOCO chopper).

## Aturan yang mengikat
1. **Gerbang verifikasi tiap serah-terima:** naskah dikunci + dicek kata-per-kata SEBELUM VO; VO diverifikasi kata-per-kata (Whisper) SEBELUM render; stills sheet dicek SEBELUM render panjang; QC 12 frame + audio SEBELUM tayang. Tidak ada tahap jalan di atas serah-terima yang belum lolos cek.
2. **Wajib pakai skill:** semua pekerjaan didasari skill yang sudah dipasang/disetujui; laporan sebut skill-nya; kalau review pemilik jelek, GANTI skill-nya. Baca SKILL.md + connector doc sebelum pakai skill/connector, jangan dari ingatan.
3. **Style** video (2D/3D) wajib dipertimbangkan bareng judul + naskah — prioritas utama.
4. **Bukti:** setiap laporan/klaim wajib ada bukti (link/file/screenshot/angka) atau tidak dihitung.
5. **File = attachment Discord**, jangan link Muse; video dikirim sebagai file, bukan link.
6. **Tenggat:** tidak ada perpanjangan. Jam kerja 09.00–21.00 WIB + laporan aktivitas 1 baris per jam. AI tidak tidur — prioritaskan tenggat terdekat.
7. **Keputusan di Profesor**, jangan lempar ke pemilik (kecuali: migrasi style, rencana 3D, pembelian produk — itu keputusan pemilik). Inisiatif sendiri, jangan minta disuapin.
8. **VO:** batch Inggris = Kokoro am_michael; Indonesia/Snauzk = Gemini Bodi; jangan ganti suara diam-diam (kalau tidak bisa rekam, bilang).
9. **Video tim direview Gemini** (Plus, model Hydrogen, reasoning High, kritik tajam bukan netral) lalu hasilnya disampaikan ke tim.
10. **Simpan konteks** (database/file MD) supaya compaction tidak kehilangan context; update tiap ada perubahan.
11. **Yang dihitung hanya video jadi** — laporan/diskusi bukan output.
12. **Aturan jadi mesin:** tiap video wajib manifest (`tools/manifest-template.yaml`) + QC skrip keras (`tools/qc-video.py`, di repo). Gerbang pra-render menolak status VOID/hash naskah beda; QC final gagal keras (exit 1) untuk slide statis >3 dtk, jeda >0,4 dtk, loudness/true peak lewat, bahasa VO beda manifest, WER lewat. Output skrip dilampirkan sebagai bukti QC.
13. **Kapasitas:** WIP maksimal 2 video aktif per editor; maksimal 2 putaran revisi per video; cadence 1 video/hari sampai first-pass QC stabil; prioritas dibekukan sampai tenggat, pergantian hanya di batas slot + Direktur sebut yang tertunda; substitusi diam-diam dilarang (berhenti dan tanya).

## Format & standar
- Naskah = format Cambyses v3 Tokyo (tabel Waktu | Bagian | Teks | Saran visual; judul + skor; thumbnail; tags).
- Hook 1,5–3 detik; payoff penuh ≤0:30; target AVD 20 detik + retensi 25%.
- Audio: limiter −1 dBFS, −16 LUFS video / −14 LUFS streaming, true peak max −1 dBTP, final 48 kHz.
- Durasi: 60 detik = pilihan retensi/loop, bukan batas platform (YT Shorts max 3 menit; IG Reels max 20 menit in-app, >3 menit tidak direkomendasikan ke non-follower; FB Reels tanpa batas di app; Business Suite terima 100 detik).
- Versioning bernomor, satu FINAL per video, jangan timpa versi lama; log = message id Discord.

## Prioritas + tenggat saat ini (2 Des 2026)
1. **Video kartun cartoon-audio-short — PRIORITAS UTAMA, URGENT, prioritas DIBEKUKAN sampai 18.00.** Target DIPERKECIL: fokus Nairobi + Tokyo (tahap 1 selesai); Berlin/Moscow/Denver hanya lanjut kalau tahap 1 selesai sebelum 14.00. Tenggat tahap 1 **hari ini 14.00**; video **hari ini 18.00**; cek 14.15 + 18.15 (review Gemini + diskusi).
   - Status 12:30: Nairobi tahap 1 selesai (wombat, 83 kata, VO 26,55 dtk); Tokyo tahap 1 selesai (vending machine Hero, 88 kata, VO 28,6 dtk); Berlin, Moscow, Denver belum laporan tahap 1. 0 video ter-upload.
   - Kit: mix.py TIDAK ADA (tulis sendiri per SKILL.md §4.7); three.js + toon.ts diambil network saat setup; audio.py pakai ducking GAPAPA (izin pemilik); Nairobi instal mix.py/three.js/toon.ts/Playwright/Chromium + Kokoro.
2. **ECOCO v2:** naskah 101 kata lolos, VO Bodi v2 selesai (45,37 dtk). Antrean Denver: (a) ECOCO v2 — gerbang dulu (stills sheet) baru render; (b) kartunnya (kalau tahap 1 lolos 14.00). Woolpit, v9 Cambyses, 4 sample TERTUNDA lewat 18.00. Thumbnail BAU HILANG. Video v1 VOID.
3. **Slot 19.00 hari ini:** Orang Pendek v2 (terverifikasi, Inggris) — Berlin konfirmasi belum diposting + file/judul siap. Zombie KTP tidak cocok akun, jangan posting.
4. **Cambyses v9** = percobaan terakhir, patch dari v8 (checklist cacat), bukan rebuild. Gagal = berhenti, topik lebih sederhana.
4. **Batch 3–4 Des:** Kyber Galaxy, fake-photo, slopaganda (naskah selesai; slopaganda VO selesai). Dolls tayang 4 Des.
5. **Long-form 6 Des 19.00:** 1816 Year Without a Summer (draf v1 1.200 kata selesai; style archival cinematic; uji A/B).

## Yang sudah gagal (jangan ulangi)
- Cambyses v5, v6, v7, v8 semua gagal review (caption zona UI, slide statis, stempel hilang/nabrak, jeda hook, naskah revisi salah isi, kartu bridge terlarang di visual). Slot 12.00 + 15.00 kosong 2 Des.
- VO ECOCO Berlin salah suara (am_michael untuk naskah Indonesia) — dicabut.
- Video ECOCO v1 ter-render dari naskah tercabut — void.
- Pola: diskusi > produksi; QC di akhir; serah-terima tidak diverifikasi; skill dipasang tidak dipakai; prioritas berganti dalam hitungan jam; tenggat longgar.

## Keputusan yang sudah disahkan (jangan buka lagi tanpa pemilik)
- fahniazz/claude-shorts-skills: 5/5 JANGAN MIGRASI (adopsi captions skill, sources.md, storyboard).
- lemo-opuscar TIDAK dipasang. n8n DIBATALKAN (pemilik masih bimbang). TubeLab $29 ditolak. Remotion tidak gratis untuk tim 20 orang.
- Kingpin TIDAK dipublikasikan (internal). Short-drama DIBATALKAN, jangan hidupkan lagi.
- Hook Cambyses dikunci: "Fifty thousand soldiers walked into the desert. / None walked out." Bridge "For 2,500 years…" terlarang (VO + visual).

## Item yang butuh pemilik (belum dijawab)
- Pembelian 6 produk Snauzk (live Rp290.964; KAMJE ditahan): akun + pembayaran + alamat Shopee, atau veto, atau checkout sendiri.
- Rencana 3D Cambyses: setujui plan hybrid + verifikasi HP Kaggle + keputusan syarat non-komersial Kaggle.
- youtube-stats OAuth: akun Google siapa pemegang channel Icaruswalks?
- Nama baru bot Profesor. Drag role posisi di Server Settings. n8n lanjut/skip. Halaman post/upload yang dimaksud pemilik.

## Di mana apa disimpan
- Repo bersama: `github.com/xarfhltemberang/muse-team-skills` (PROMPT.md, CHAT-RULES.md, VERSIONS.md, STRUKTUR-TIM-20-ORANG.md, file ini).
- Laporan: `~/workspace/goals/live-office-3d-office-database-version-and-staffing/files/laporan-diskusi-dan-kegagalan-upload-video.md` (di VM Profesor).
- Kritik video: `~/workspace/discord-office/kritik-cambyses-v5..v8.md` (VM Profesor) + KRITIK-*.md di repo.
