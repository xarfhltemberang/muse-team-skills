# Versioning Video

Aturan tetap Departemen Konten (1 Des 22.37 WIB): setiap video punya nomor
versi yang jelas, supaya semua orang bisa lihat "v.xx bagusnya di mana,
v.xx kurangnya di mana" — tanpa harus nanya atau nebak file mana yang
terbaru.

## Aturan

1. Setiap video punya nomor versi: v1, v2, v3... v1 = draf pertama yang
   dikirim ke channel.
2. Nama file: `<topik>-v<n>.mp4` — contoh: `cambyses-v1.mp4`,
   `orang-pendek-v2.mp4`. Jangan kirim file tanpa nomor versi.
3. Setiap versi yang dikirim ke channel WAJIB disertai catatan singkat:
   (a) apa yang berubah dari versi sebelumnya, (b) bagus di mana,
   (c) kurang di mana, (d) verdict: LANJUT / REVISI / FINAL.
4. Catatan yang sama dicatat di log bawah ini — satu baris per versi.
5. Hanya ada SATU versi FINAL per video, dan hanya file FINAL yang boleh
   dipakai buat posting.
6. Jangan timpa file versi lama — versi lama tetap ada buat perbandingan.
7. File dikirim langsung di Discord sebagai file (bukan link Muse);
   log mencatat ID pesan Discord-nya, bukan link.

## Log versi

| Video | Versi | Tanggal | File | Durasi | Berubah dari sebelumnya | Bagus di mana | Kurang di mana | Verdict |
|---|---|---|---|---|---|---|---|---|
| Kingpin | v1 | 29 Nov 2026 | kingpin-9x16-motion-muse.mp4 | 67 dtk | Build motion-muse pertama, VO Fikri (ElevenLabs, file user) | Build pertama jalan penuh | Naskah menggantung di akhir ("dan itulah alasan kenapa...") | Diganti v2 |
| Kingpin | v2 | 30 Nov 2026 | kingpin-9x16-motion-muse-v2.mp4 | 56 dtk | Naskah dipangkas 141→121 kata, VO baru Bodi | Ending benar, lebih padat | Gerakan masih dasar | Diganti v3 |
| Kingpin | v3 | 30 Nov 2026 | kingpin-9x16-motion-muse-v3.mp4 | 56 dtk | Gerakan dibangun ulang (Disney 12 principles), review APPROVE | Gerakan terbaik | BigWord kepotong ~10 frame saat slam; scene jaws 1,17 dtk low-motion | Diganti v4 |
| Kingpin | v3 VO-only | 30 Nov 2026 | kingpin-9x16-motion-muse-v3-vo-only.mp4 | 56 dtk | Musik + SFX dihapus, VO saja | Bersih, VO saja | Tanpa SFX | Varian |
| Kingpin | v4 | 1 Des 2026 | kingpin-9x16-motion-muse-v4.mp4 | 84,6 dtk | Naskah revisi Berlin 192 kata, 2 scene baru, musik baru | Paling lengkap, fakta dicek Berlin | Internal saja, TIDAK dipublikasi (bahasa Indonesia) | FINAL internal |
| Zombie KTP | v1 (silent) | 30 Nov 2026 | ZombieKTP.mp4 | 56,6 dtk | Episode pertama, tanpa VO | Cerita jalan, subtitle Indonesia | Tidak ada yang ngomong | Diganti versi VO |
| Zombie KTP | v2 (VO) | 30 Nov 2026 | ZombieKTP-vo.mp4 | 56,6 dtk | VO Bu Rina Aoede, Pak Zom Bodi | Semua dialog terdengar, subtitle nyala | — | FINAL, siap posting |
| Cambyses | v1 | 1 Des 2026 | — (tidak dikirim ke channel) | 36 dtk | Uji gaya Visual Investigation pertama, kode sendiri | Gaya terbukti | Subtitle meleset ~1 dtk | Diganti v2 |
| Cambyses | v3 (clean) | 1 Des 2026 | cambyses-visual-investigation-1080x1920-v3-clean.mp4 | 36 dtk | Narasi diperpanjang sampai 35,8 dtk (baris penutup baru "The desert never gave them back"), musik akhir tidak lagi fade (-20/-23 dB vs -34,6 dB), lingkaran merah dihapus ("None walked out" merah besar), foto generated (gurun + badai pasir) mengisi ruang bawah, end card background ganti foto gurun gelap | Ekor sepi hilang, visual tidak lagi teks melulu | Caption masih di zona UI (y=1770-1850), klaim masih absolut ("no trace ever found"), font/label/dot grid/peta belum disentuh, end card tetap 5 dtk statis + teks sumber kecil + tanpa pertanyaan pemancing komen; naskah revisi Tokyo (126 kata, "no confirmed trace") belum dirender — film masih pakai naskah lama | REVISI → v4 (sisa kritik pemilik + render naskah revisi) |
| Cambyses | v2 | 1 Des 2026 | cambyses-visual-investigation-1080x1920.mp4 | 36 dtk | Subtitle diperbaiki, counter selesai detik 21 pas "No bodies"; plugin tidak dipasang, pipeline buatan tangan | Hook angka kuat, ide dot grid 50.000→0 terbaik, frame KNOWN vs UNRESOLVED rapi | Narasi berhenti 28,2 dtk, 8 dtk akhir cuma drone -34 dB; VO datar; teks-di-atas-hitam semua tanpa gambar; caption di zona UI (y=1770-1850); klaim absolut "no trace ever found" | REVISI → v3 (kritik pemilik 1 Des 23:14, 6 prioritas; file lengkap `~/workspace/discord-office/kritik-cambyses-v2.md`) |
| Cambyses | v5 | 2 Des 2026 | cambyses-v5.mp4 | 59,7 dtk | Naskah v5 Tokyo 130 kata, VO am_michael 58,71 dtk, render jalur B Denver (Visual Investigation: hook 50.000 SOLDIERS 0 BODIES, peta Thebes–Siwa, kartu Herodotus, blok Dakhla Petubastis, CTA loop) | Hook kuat, struktur rapi, identitas konsisten, sumber disebut | Caption menimpa kartu 525 BC + stempel UNFOUNDED/COVER STORY, label peta terpotong, caption di zona UI (y≈1560–1680), slide Herodotus statis ~16 dtk, caption akhir terpotong "because", bitrate 0,5 Mbps, jeda hening 0–1, 4–5, 6–7 dtk | REVISI → v6 (review 2 Des 09:17 + verifikasi 12 frame; file lengkap `~/workspace/discord-office/kritik-cambyses-v5.md`) |
| Cambyses | v6 | 2 Des 2026 | cambyses-v6-2026-12-02.mp4 (master 75,8 MB; salinan QC 2,5 MB di #produksi) | 59,7 dtk | Revisi v5: judul penuh "50,000 Soldiers. No Storm. No Bodies.", hook "NO STORM?", stempel DISPUTED/ONE THEORY, gaya arsip 2D gelap; VO v5 am_michael 58,71 dtk | Hook kuat, struktur rapi, stempel dilunakkan, kartu 525 BC tidak lagi tertutup caption | Menyimpang dari script yang dikunci (beat tambahan "For 2,500 years", durasi 59,7 vs ~53 dtk), kontradiksi fakta ("80 years" vs "centuries later", "0 BODIES" vs klaim tulang 2009), kartu Herodotus statis ~18 dtk, jeda senyap di hook, -17,1 LUFS mono, caption di zona UI, CTA menggantung "because…" | TIDAK TAYANG — REVISI → v7 target 15.00 (review pemilik skor 5/10 + verifikasi 12 frame; file lengkap `~/workspace/discord-office/kritik-cambyses-v6.md`) |
| Cambyses | v7 | 2 Des 2026 | cambyses-v7-2026-12-02.mp4 (master 67,3 MB; salinan QC 1,3 MB di #produksi) | 53,0 dtk | Revisi v6: caption desync diperbaiki, VO "about a century later" (selaras layar), durasi ditekan ke 53 detik; VO 115 kata 52,70 dtk am_michael | Caption sinkron 0:00–0:52, fakta Herodotus selaras, durasi pas target, rute VO diperbaiki ("midway to Siwa") | Jembatan liar DIPERTAHANKAN, daging script v3 dipotong ("of Persia had just conquered Egypt, and he", "west", "by the Castiglioni brothers", "who held the oasis then", "Egyptologist Olaf", "because" — loop mati), stempel masih DISPUTED/ONE THEORY, Title Card 0:00 masih ada, CTA rangkap tiga, kartu Herodotus statis 18 detik, Dakhla masih "Dakka", jeda senyap hook, -17,17 LUFS, tanpa SFX | TIDAK TAYANG — REVISI → v8 Final Cut (review pemilik + verifikasi 12 frame + transkrip; file lengkap `~/workspace/discord-office/kritik-cambyses-v7.md`) |
| Orang Pendek | v2 | 1 Des 2026 | orang-pendek-final-v2-icaruswalks.mp4 | 57 dtk | Kicker diperbaiki jadi ICARUSWALKS | Kicker terverifikasi, audio normal | Hening 2,2 dtk di end card (penutup normal) | FINAL, masuk jadwal |
| Vault | v6 | 19 Nov 2026 | bank-vault-explainer-v6.mp4 | 75 dtk | Gold rings dihapus | Bersih, tanpa lingkaran | — | FINAL |
| Submarine | v1 | 19 Nov 2026 | submarine-explainer.mp4 | 82 dtk | Gold rings dihapus | Bersih, tanpa lingkaran | — | FINAL |

Catatan: v1 Orang Pendek (kicker masih UNTAUGHT HISTORY) tidak masuk log
karena diganti sebelum diverifikasi; v1–v5 Vault tidak dipakai (gaya
breakdown ditolak).
