# Keputusan VO batch Inggris — 1 Des 2026 (23:52 WIB)

Keputusan diambil setelah tiga set riset masuk (Berlin 22:53, Tokyo 22:57,
Profesor 22:55 WIB). Berlaku untuk batch Inggris mulai 2 Des 2026.

## Keputusan

- **Suara utama: Kokoro `am_michael`** — gratis selamanya, lisensi Apache 2.0
  (komersial OK), jalan lokal di CPU, tanpa kunci API. Paling dekat dengan
  Bodi di register narator pria, tapi lebih datar emosinya.
- **Cadangan: Azure AI Speech S0 (berbayar)** — F0 gratis 500 ribu karakter/
  bulan tapi hak komersial hanya di S0 berbayar. Volume kita ~81 ribu
  karakter/bulan, S0 sekitar $1,20/bulan.
- **Edge TTS hanya untuk draf** — gratis tanpa kunci tapi jalur tidak resmi
  (Read Aloud), tidak ada lisensi komersial Microsoft yang jelas, pernah mati
  saat Microsoft mengganti token (Okt 2026).
- **Kokoro tidak punya SSML** — naturalness lewat tanda baca: elipsis =
  jeda dramatis 0,5-1 dtk. Hapus tag SSML sebelum generate.

## Tugas tindak lanjut

- Berlin: uji A/B `am_michael` lawan `am_fenrir` di naskah Cambyses,
  sebelum 10:00 WIB 2 Des 2026.
- Tokyo: naskah batch 2 Des ditulis dengan tanda baca Kokoro — kalimat
  pendek, titik tiga di beat dramatis.

## Catatan

- Voiceover yang dipakai di film Cambyses v2/v3 adalah ElevenLabs Adam
  (premade Inggris). Itu suara draf/test, bukan suara batch — lisensi gratis
  ElevenLabs tidak mencakup komersial.
- Sample perbandingan suara (Bodi vs Kokoro am_michael, teks hook Cambyses
  yang sama) ada di tangan pemilik sejak 1 Des 23:05 / 23:30 WIB.
