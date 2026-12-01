# Render 3D Blender di GPU Gratis — Kaggle + n8n

> **Keputusan 1 Des 2026, 17.34 WIB: n8n DIBATALKAN.** Render dijalankan Muse
> langsung dari VM (Kaggle CLI + token sudah ada) — tanpa VPS, tanpa n8n.
> Workflow n8n di bawah ini jadi arsip. Pembagian tugas: Muse (Direktur Konten
> merangkap Kepala Produksi) mengeksekusi render di Kaggle — token Kaggle
> dipegang Muse, bukan tim; Berlin (Produksi) menyiapkan scene `.blend`;
> Tokyo tetap Naskah.

Arsitektur yang disepakati 1 Desember 2026: VM Muse tidak punya GPU, jadi
render 3D Blender jalan di GPU gratis Kaggle (T4), diorkestrasi n8n.

## Alur

```
Office / Discord (minta render)
  → POST /webhook/render-3d {job_name, blend_url, start_frame, end_frame, res_x, res_y}
  → n8n (workflow n8n-blender-render.json)
  → kaggle kernels push (GPU T4, script blender-kaggle-kernel/render.py)
  → poll status tiap 5 menit (maks 24x = 2 jam)
  → kaggle kernels output (download render.mp4)
  → Discord (kabari selesai/gagal) + jawab webhook
```

## File di repo ini

- `blender-gpu-notebook.ipynb` — notebook Kaggle/Colab buat coba manual:
  cek GPU → install Blender 4.2 → scene test (block-out → kamera → 3-point
  light → Cycles GPU 256 sample + denoise) → still 9:16 + turntable 48 frame
  → MP4. Ada juga cell buat render `.blend` sendiri.
- `blender-kaggle-kernel/` — template kernel script Kaggle (`render.py` +
  `kernel-metadata.json`) yang dipakai workflow n8n.
- `n8n-blender-render.json` — workflow n8n import-ready (15 node).

## Skill yang dipakai

`blender-pro-workflow` (roble3/cc-blender-skill, 2.9K installs) — urutan
11 langkah (reference → block-out → kamera → light v1 → geometri →
material → light v2 → detail → render → composite → export), test murah
dulu (EEVEE), final Cycles 256 sample + denoise. Terpasang di
`~/.agents/skills/blender-pro-workflow/`.

## Yang dibutuhkan dari owner (belum ada)

1. **Akun + API token Kaggle** — buat di kaggle.com/settings/api, simpan
   sebagai `~/.kaggle/kaggle.json` di host n8n (dan di VM ini kalau mau
   push manual). Tanpa ini tidak ada yang bisa jalan.
2. **n8n self-hosted (VPS)** — workflow pakai node Execute Command, yang
   TIDAK ADA di n8n Cloud. n8n Cloud tidak bisa menjalankan workflow ini.
3. **Webhook URL n8n** — Production URL dari n8n-nya (panel Otomasi n8n
   di Live Office masih BELUM TERHUBUNG sampai URL ini diisi).
4. Env di host n8n: `KAGGLE_USERNAME` (username Kaggle) dan
   `DISCORD_WEBHOOK_URL` (webhook channel konten, buat kabar render).

## Batasan jujur

- Kaggle GPU gratis: ~30 jam/minggu, sesi maks ~12 jam, ephemeral (file
  hilang kalau sesi mati). Render panjang dibagi per chunk frame.
- Colab: TIDAK ada API eksekusi resmi — notebook di atas bisa jalan di
  Colab, tapi hanya manual, tidak bisa diorkestrasi n8n.
- First run: download Blender ~300 MB + test render, siapkan 5-10 menit.
- Kalau render sudah rutin harian: RunPod / Paperspace (berbayar per jam
  GPU, selalu nyala) lebih cocok daripada Kaggle gratis.

Terakhir diperbarui: 1 Desember 2026, 17.15 WIB.
