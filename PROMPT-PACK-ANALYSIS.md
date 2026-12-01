# Analisis Prompt Pack — 47 Dokumen Video AI (45 unik)

Sumber: zip dari Google Drive (`drive-download-20261201T082641Z-1-001.zip`,
6 MB), 47 file .docx/.doc, total ~135.000 kata. Semua teks diekstrak dan
dibaca (46 .docx langsung, 1 .doc via LibreOffice).

## Apa isinya

Satu paket "meta-prompt": tiap dokumen adalah instruksi yang ditempel ke AI
(Claude) supaya AI itu berubah menjadi generator prompt gambar/video per
scene, untuk satu gaya visual + satu niche video faceless YouTube. Ini bukan
prompt gambar jadi — melainkan prompt yang MEMBUAT prompt.

Anatomi tiap dokumen (paling lengkap: BLACK ANIMATIONS, 5.114 kata):

1. Peran ("You are a professional AI documentary filmmaker...").
2. Alur kerja: SCRIPT FIRST, lalu 3 pilihan (custom scene / buatkan script /
   script sendiri).
3. Character lock: deskripsi karakter tetap yang diulang verbatim di setiap
   prompt.
4. Style lock: anchor gaya tetap di akhir setiap prompt (mis. "Clean
   cinematic 2D vector-like stickman illustration... 16:9 widescreen, no
   text, no watermark").
5. Aturan scene: tiap full stop + koma setelah 5 kata atau lebih = 1 scene
   baru; split per 30 scene; 10-1000 scene per video.
6. Paket produksi per scene: IMAGE PROMPT + EXACT VOICEOVER LINE + estimasi
   durasi (narasi 135-150 kata/menit).
7. Formula naskah 6 babak (long video ~1.600 kata: hook 150, beginning 250,
   new reality 250, escalation 350, revelation 300, ending 300; reel 200
   kata; long video 2x800 kata).
8. "How to use it": tempel ke Claude, jawab 3 pertanyaan awal, generate
   gambar di Google Flow / Nano Banana, animasikan di Grok; konsistensi
   karakter dengan crop wajah.

## Inventaris (7 gaya, 45 unik)

| Gaya | File | Niche |
|---|---|---|
| 2D Animations | 25 (24 docx + 1 doc) | History x5, Finance x2, Horror x2, Crime, Dark documentary, Space, Dinosaur, Ancient human x2, Anime, Army, Workout, Wolf (IG Stories), POV, American Wild West, Oil painting finance, Black animations (What-If) |
| Stick Animations | 7 | History (type 1-4), Current documentary, Relationship, Type 6 (PastWithMax style) |
| Realistic Documentary | 6 | Prehistoric, Realistic history, Space, Wildlife (BBC Earth style), Sci-fi "What if", Stick type 6 |
| 3D / Pixar | 3 | 3D Pixar cartoons, 3D (casino/business), Zack D. Films (channel-style cloning) |
| VOX | 3 | History, Crime, Business |
| Paper Cut | 2 | Finance, History |
| Vector | 1 | Health |

## Duplikat (bersihkan)

- STICK ANIMATION TYPE 6 ada 2x (di folder REALISTIC DOCUMENTARY dan STICK
  ANIMATIONS) — identik, md5 sama.
- STICK ANIMATION TYPE 5 = STICK ANIMATION CURRENT DOCUMENTARY — identik.
- Jadi 47 file = 45 konten unik.

## Kekuatan

- Template paling lengkap: BLACK ANIMATIONS (5.114 kata) dan PREHISTORIC
  DOCUMENTARY (5.157 kata) — sistem produksi penuh (naskah + prompt + VO +
  kontinuitas).
- Konsistensi karakter dikunci dengan deskripsi verbatim + reference image —
  masalah utama video AI faceless sudah diatasi di level prompt.
- Formula naskah 6 babak siap pakai, dengan aturan scene yang presisi
  (full stop/koma).
- 20+ niche terpetakan — bahan riset ide langsung.

## Keterbatasan (jujur)

- TIDAK ADA 9:16 di semua file; 16:9 hanya disebut di 7 file; "YouTube
  Shorts" tidak disebut sama sekali. Paket ini dibangun untuk long-form
  horizontal (6-10 menit) + reel 1-2 menit (format tidak ditentukan). Untuk
  rutinitas 3 video Inggris/hari (Shorts vertikal), style anchor harus
  ditambah 9:16 + framing vertikal.
- Tool lock-in: Claude (host) + Google Flow / Nano Banana / Grok. Tidak ada
  Midjourney, Leonardo, Pika, Hailuo; Runway dan Kling masing-masing 1 file.
  Tidak nyambung langsung ke pipeline Remotion/motion-muse kantor — paket
  ini membuka lini produksi BARU (video faceless berbasis gambar AI), bukan
  plug-in ke pipeline yang ada.
- Dokumen tertipis: 3D PIXAR CARTOONS (479 kata), ARMY CARTOON (886 kata).
- Semua prompt dan narasi berbahasa Inggris (cocok dengan rutinitas Inggris).
- Konsistensi karakter masih manual (crop wajah + tempel manual di Nano
  Banana).

## Pembagian per peran

- Tokyo (Kepala Naskah): semua formula naskah + VO — BLACK ANIMATIONS,
  HISTORY TYPE 1-5, VOX HISTORY/CRIME/BUSINESS, PREHISTORIC, REALISTIC
  HISTORY, STICK TYPE 3, POV VIDEOS, WOLF.
- Profesor/Produksi: semua style lock + tool chain (Flow/Nano Banana/Grok)
  — BLACK ANIMATIONS, PAPER CUT HISTORY, ZACK D. FILMS, REALISTIC
  DOCUMENTARY.
- Berlin (Kepala Publikasi): peta format (reel vs long, aturan thumbnail —
  disebut di 25 file) + daftar niche untuk jadwal publikasi.
- Riset (kosong): daftar 20+ niche di atas sebagai bahan ide.

## Cara pakai di tim

1. Pilih gaya + niche dari tabel.
2. Tempel dokumennya ke Claude, jawab 3 pertanyaan awal.
3. Hasilkan naskah (atau tempel naskah sendiri) → prompt per scene + VO line.
4. Generate gambar (Flow/Nano Banana) → animasikan (Grok) → rakit + VO
   (Bodi).
5. Adaptasi vertikal: tambah "9:16 vertical" ke style anchor sebelum generate
   untuk Shorts.

File asli (zip, 6 MB) dibagikan di Discord #general Departemen Konten.
Analisis ini ringkasannya; teks lengkap ada di zip.

## Adaptasi 9:16 (1 Desember 2026, 15.51 WIB — user: "wajib 9:16")

Pack asli 16:9 long-form, tidak bisa dipakai untuk Shorts. Semua 45 dokumen
unik diadaptasi ke vertikal 9:16 (file: `prompt-pack-9x16.zip`, 5,5 MB):

- Blok "9:16 VERTICAL — MANDATORY" disisipkan di awal tiap dokumen: format
  9:16 (1080x1920), satu subjek di tengah, utamakan close-up/medium shot,
  tanpa wide shot, establishing shot pakai vertical tilt, safe zone 60%
  tengah (15% atas/bawah tertutup UI Shorts/Reels), gerakan kamera vertikal
  saja.
- 44 penggantian aspek/komposisi terverifikasi: "16:9 widescreen" (13x) dan
  "16:9" (6x) → "9:16 vertical"; "wide shot" (13x) → "vertical shot";
  "wide establishing shot" (3x, termasuk 1 kapital) → "vertical establishing
  shot"; "wider shots" → "taller vertical shots"; "medium-wide shot" →
  "medium shot"; "wide cinematic compositions" → "tall vertical
  compositions"; "wide landscape" → "tall vertical scene"; "panoramic camera
  movement" → "vertical tilt camera movement".
- TIDAK diganti (sengaja, dicek konteksnya): "landscape" (20x — semuanya
  pemandangan, mis. "mountain landscape"), "horizontal" (9x — fitur wajah/
  tubuh, mis. "horizontal mouth"), "portrait" (6x — potret subjek),
  "wide ... eyes" (mata terbelalak).
- Verifikasi: 0 sisa "16:9"/"widescreen"/"wide shot" di luar blok larangan;
  "9:16" muncul 155x; blok hadir di 45/45 file; gambar referensi di dalam
  .docx tetap utuh (edit in-place via python-docx).
- Yang TIDAK berubah: formula naskah, aturan scene, VO line, tool chain
  (Flow/Nano Banana/Grok). Adaptasi hanya mengubah framing visual.

Terakhir diperbarui: 1 Desember 2026, 15.51 WIB.
