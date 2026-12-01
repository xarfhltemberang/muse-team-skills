# Kernel Kaggle — render Blender GPU

Template kernel script untuk pipeline render 3D (dipakai workflow n8n
`n8n-blender-render.json`).

- `render.py` — install Blender 4.2, download `.blend` dari URL, render
  frame START-END dengan Cycles GPU (256 sample + denoise), rakit MP4 ke
  `/kaggle/working/render.mp4`.
- `kernel-metadata.json` — ganti `KAGGLE_USERNAME/JOB_SLUG` dan `JOB_NAME`
  per job. `enable_gpu: true` wajib (tanpa ini kernel jalan di CPU).
- Placeholder di `render.py` (`__BLEND_URL__`, `__START__`, `__END__`,
  `__RES_X__`, `__RES_Y__`) diganti workflow n8n sebelum push.
- Jalankan manual: `kaggle kernels push -p .` (butuh `~/.kaggle/kaggle.json`
  di mesin yang menjalankan — akun Kaggle user).
