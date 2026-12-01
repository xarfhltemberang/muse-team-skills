# Kritik pemilik — Film Cambyses v2 (Visual Investigation)

Sumber: pesan pemilik, 1 Des 2026 23:14 WIB. Disampaikan verbatim ke Berlin
(format) dan Tokyo (naskah) sebagai daftar perbaikan v3.

Satu catatan dulu: pemilik tidak punya alat transkripsi audio di sisinya, jadi
penilaian VO hanya dari pola energi suara dan caption di layar. Penilaian
intonasi, pelafalan, atau suara VO-nya sendiri adalah dugaan.

## Gambaran umum

Video 36 detik, 1080x1920, gaya "case file" gelap dengan aksen merah.
Strukturnya rapi: hook angka, peta, kutipan Herodotus, dot grid, verdict, end
card. Konsepnya kuat dan konsisten. Masalahnya ada di eksekusi, terutama di
ruang layar, ritme, dan akhir video.

## Hook (0-4 detik): bagus, tapi kurang tajam

Yang berhasil: "50,000 soldiers walked into the desert" lalu "None walked out"
muncul di detik ke-2. Angka besar dan kontras tinggi, jadi mudah ditangkap.

Yang kurang: dua kalimat itu terlalu terpisah. "None walked out" adalah kalimat
paling kuat, tapi baru muncul setelah 2 detik dan tampil lebih kecil dari
angka. Lingkaran merah yang menggambar diri di sekitar teks terasa dekoratif
dan tidak menunjuk apa-apa, jadi malah menutupi angka.

Caption bawah menumpuk: di detik 0 ada teks "525 BC. King Cambyses sends
50,000 men…" yang mengulang isi headline. Penonton membaca dua teks dengan
informasi sama, dan hook jadi tidak fokus. Sebaiknya caption baru masuk
setelah hook selesai.

Saran: buka langsung dengan "None walked out" atau pertanyaannya ("Where did
50,000 soldiers go?"). Fakta kronologinya ditaruh sesudahnya.

## Naskah

Kuat: "No bodies. No weapons. No trace ever found." dan "The story is known.
The ending is not." Ritme kalimatnya pendek dan punya nada dokumenter.

Redundan: pesan "tidak ada jejak" diulang tiga kali: "None walked out",
"No trace found" di dot grid, lalu "No trace. No bodies. No answer." di end
card. Untuk 36 detik itu terlalu banyak, padahal ada informasi yang belum
dipakai, misalnya apa teori ambush versus badai, siapa sumbernya, dan kenapa
ceritanya penting.

Narasi macet di tengah: setelah kutipan Herodotus tidak ada hal baru sampai
verdict. Bagian dot grid (kira-kira 8 detik) hanya memperlihatkan 50.000
menjadi 0 tanpa informasi tambahan.

Klaim terlalu absolut: "no bodies ever found" dan "no trace ever found" bisa
dibantah. Ada klaim temuan arkeologis dari ekspedisi Castiglioni di sekitar
2009 yang diperdebatkan. Lebih aman: "no confirmed trace". Itu juga selaras
dengan label "unproven" di layar verdict.

Sumber: Herodotus menulis ratusan tahun setelah kejadian dan, menurut beberapa
pembacaan, lewat cerita pihak lain. Itu layak disebut sekilas supaya klaimnya
tidak terdengar seperti fakta langsung.

Beda caption dan layar: kutipan di kartu berbunyi "buried them in the sand",
sedangkan caption bawah "buried them in sand". Kecil, tapi mengganggu di video
yang mengusung gaya investigasi.

## Animasi dan visual

Dot grid: ide terbaik di video ini. 500 titik dengan skala 1 titik = 100 orang
mudah dipahami, dan transisi putih ke merah berongga menyampaikan "hilang"
tanpa kata. Sayangnya terasa lambat dan tidak ada momen dramatis. Kalau
titiknya hilang bergelombang, atau satu titik terakhir tinggal sebentar
sebelum padam, dampaknya jauh lebih besar.

Peta: garis rute putus-putus yang tumbuh sudah bagus. Tapi peta skematis tanpa
konteks geografis (tidak ada garis pantai, tidak ada tanda jarak yang jelas)
terasa abstrak. "Distance 400 km inferred" muncul terlambat dan kecil.

Kutipan: efek mengetik lalu highlight merah muda sudah tepat. Tapi kartunya
dipakai hanya sepertiga, sisanya kosong.

Ruang kosong: ini kelemahan visual terbesar. Di hook, kartu kutipan, dan dot
grid, setengah bawah layar kosong, sementara informasi menumpuk di atas. Pada
layar vertikal, hasilnya tampak seperti desain untuk layar landscape yang
dipaksa ke portrait.

Tipografi: font bawaan sistem (jenis DejaVu) terlihat generik dan mengurangi
kesan "investigasi premium". Font sans geometris atau serif editorial plus
monospace untuk label akan terasa lebih terarah.

Safe zone: caption berada sekitar y=1770-1850 dari 1920. Itu masuk area yang
tertutup UI TikTok, Reels, dan Shorts (username, deskripsi, tombol). Naikkan
sedikit, ke kisaran y=1400-1550.

Label kecil di atas: teks seperti "CASE FILE · 525 BC" berukuran kecil dan
abu-abu. Di ponsel hampir tidak terbaca.

## VO dan audio (dari analisis sinyal)

VO berjalan terus dari detik 0 sampai sekitar 28, tanpa jeda yang berarti.
Tidak ada ruang napas. Di momen "None walked out" dan "No bodies. No
weapons." jeda satu detik akan sangat menambah bobot.

Tidak ada musik atau sound design yang terdeteksi selama VO. Energi frekuensi
rendah hanya sekitar 7-8%, jadi VO tampak berdiri sendiri tanpa bed musik,
whoosh peta, atau hit saat angka menjadi nol. Untuk gaya dokumenter misteri,
ini terasa datar.

Setelah ~28 detik, VO berhenti dan hanya drone rendah pada sekitar -34 dB
selama sekitar 8 detik. Itu bagus sebagai ambience, tapi terlalu panjang dan
terlalu pelan. Penonton kemungkinan sudah menggeser ke video berikutnya
sebelum end card selesai.

Level VO rata-rata sekitar -19.7 dB dengan puncak -1.9 dB. Itu cukup aman,
tapi puncaknya dekat clipping. Pastikan dikompres dan dinormalisasi ke
kisaran -14 LUFS untuk media sosial.

## Ending

Verdict "KNOWN vs UNRESOLVED" adalah ringkasan yang jelas dan visualnya rapi.
Tapi end card terlalu lama dan statis (sekitar 5 detik tanpa gerak apa pun),
dan teks sumber di bawah kecil sekali.

Tidak ada CTA atau pertanyaan pemancing komentar. Misalnya: "Badai pasir atau
penyergapan? Pilih satu." Itu akan mendorong interaksi, dan verdict-nya
memang sudah menyiapkan dua pilihan itu.

Judul "THE LOST ARMY OF CAMBYSES" hanya muncul di akhir. Menaruhnya (kecil)
sejak awal membantu penonton yang masuk di tengah.

## Prioritas perbaikan

1. Ubah hook: "None walked out" naik ke detik 0-1, hapus lingkaran
   dekoratif, tunda caption.
2. Isi ruang kosong bagian bawah (perbesar kartu, dot grid, dan peta, atau
   pusatkan komposisi) dan naikkan caption keluar dari area UI.
3. Tambah musik dan sound design, plus jeda VO di dua momen kunci.
4. Potong pengulangan "no trace" dan pakai waktunya untuk satu informasi baru
   (misalnya teori ambush atau klaim arkeologi yang diperdebatkan).
5. Lunakkan klaim absolut menjadi "no confirmed trace".
6. Pendekkan end card, besarkan teks sumber, tambah pertanyaan pemancing
   komentar.

## Corroborasi Profesor (cek independen, 1 Des 23:11-23:13 WIB)

- Transkrip Whisper (medium, lokal): VO 0,8–28,2 dtk — "525 BC. King
  Cambyses of Persia sends 50,000 soldiers into the western desert...
  2,500 years later, the desert still keeps its answer." Cocok dengan temuan
  pemilik (VO berhenti ~28 dtk).
- Level audio: mean -19,6 dB, max -1,9 dB — cocok dengan angka pemilik
  (-19,7 dB / -1,9 dB).
- Musik 6 detik terakhir: mean -34,6 dB — cocok dengan drone -34 dB pemilik.
- Visual: teks-di-atas-hitam semua, tanpa foto/gambar AI/footage; end card
  menulis "FILM MADE IN CODE — NO VIDEO MODEL".
- Plugin lemo-opuscar TIDAK dipakai (tidak terpasang); film dibuat Berlin
  dengan kode sendiri mengikuti gayanya. TTS/suara VO yang dipakai Berlin
  belum terkonfirmasi di channel.

## Tindak lanjut (v3, 1 Des 23:33 WIB)

Film v3-clean (`cambyses-visual-investigation-1080x1920-v3-clean.mp4`, 36 dtk,
6,3 MB) memperbaiki 3 temuan yang diterima Berlin: narasi jalan sampai
35,8 dtk (baris penutup baru), musik akhir tidak lagi hilang (-20/-23 dB),
lingkaran merah dihapus, foto generated (gurun + badai pasir) mengisi ruang
bawah, background end card ganti foto gurun gelap. Belum diperbaiki: caption
masih di zona UI, klaim masih absolut, font/label/dot grid/peta belum
disentuh, end card tetap 5 dtk statis + teks sumber kecil + tanpa pertanyaan
pemancing komen. Naskah revisi Tokyo (126 kata, "no confirmed trace",
Castiglioni disebut unfounded, Herodotus disebut menulis ratusan tahun
kemudian dari cerita orang lain) belum dirender — v4 harus memakai naskah
revisi itu. Lihat VERSIONS.md (baris Cambyses v3).
