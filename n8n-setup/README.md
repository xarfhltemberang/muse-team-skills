# Pasang n8n self-hosted (VPS) buat pipeline render 3D

Kenapa self-hosted, bukan n8n Cloud: workflow render (`n8n-blender-render.json`)
pakai node Execute Command buat menjalankan Kaggle CLI — node itu TIDAK ADA di
n8n Cloud. Jadi n8n harus jalan di VPS kamu sendiri.

## Yang disiapkan

1. **VPS** — minimal 1 vCPU / 2 GB RAM, Ubuntu 22.04/24.04
   (DigitalOcean / Vultr / IDCloudHost, sekitar $5-6/bulan).
   Arahkan subdomain ke IP VPS, mis. `n8n.domainkamu.com`.
2. **Docker + Docker Compose** di VPS:
   `sudo apt update && sudo apt install -y docker.io docker-compose-plugin`
3. **Folder ini** — copy ke VPS (mis. `scp -r n8n-setup user@vps:/opt/n8n`).
4. **File `.env`** — salin `.env.example` ke `.env`, isi semua nilainya.
5. **`kaggle.json`** — file yang sama seperti di VM Muse, taruh di
   `~/.kaggle/kaggle.json` di VPS, lalu `chmod 600 ~/.kaggle/kaggle.json`.
6. **Template kernel** — copy folder `blender-kaggle-kernel/` dari repo ke
   `/data/blender-kaggle-kernel/` di VPS.

## Jalankan

```bash
cd /opt/n8n
docker compose up -d --build
docker compose ps        # pastikan n8n + postgres jalan
docker compose logs -f n8n
```

Buka `https://n8n.domainkamu.com`, buat akun owner pertama.

## Import workflow render

1. Di n8n: Workflows → titik tiga → Import from File → pilih
   `n8n-blender-render.json` dari repo.
2. Aktifkan workflow (toggle Active).
3. Buka node Webhook → salin **Production URL**-nya
   (bentuknya `https://n8n.domainkamu.com/webhook/render-3d`).

## Sambungkan ke kantor

1. Tempel Production URL itu ke panel **Otomasi n8n** di Live Office
   (sampai sekarang masih BELUM TERHUBUNG karena URL belum diisi).
2. Kasih URL-nya juga ke Muse — biar Muse bisa trigger render dan
   memantau eksekusi lewat webhook/API n8n.

## Tes

```bash
curl -X POST https://n8n.domainkamu.com/webhook/render-3d \
  -H 'Content-Type: application/json' \
  -d '{"job_name":"test-render","blend_url":"https://contoh.com/scene.blend","start_frame":1,"end_frame":48,"res_x":1080,"res_y":1920}'
```

Cek di n8n (Executions) dan di Discord — hasil render dikabari di sana.

## Siapa yang pegang apa

- **Token Kaggle** dipegang **Muse** (VM ini, `~/.kaggle/kaggle.json`,
  mode 600) — Berlin dan Tokyo TIDAK punya token ini.
- **File di repo** (`n8n-blender-render.json`, template kernel, folder ini)
  TIDAK berisi secret apa pun — hanya placeholder.
- **Server n8n** punya kamu (VPS kamu). Muse mengoperasikannya lewat
  webhook/API setelah kamu kasih URL-nya; Berlin/Tokyo tidak menyentuh
  kredensialnya.
