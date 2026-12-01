# Kernel script Kaggle: render Blender 3D di GPU.
# Placeholder __BLEND_URL__, __START__, __END__, __RES_X__, __RES_Y__
# diganti workflow n8n sebelum `kaggle kernels push`.
import os, subprocess, time
BLEND_URL = '__BLEND_URL__'
START, END = __START__, __END__
RES_X, RES_Y = __RES_X__, __RES_Y__
OUT = '/kaggle/working'
os.makedirs(OUT, exist_ok=True)

# 1. GPU check — STOP kalau tidak ada GPU
r = subprocess.run(['nvidia-smi'], capture_output=True, text=True)
assert r.returncode == 0, 'TIDAK ADA GPU. Aktifkan GPU di kernel (enable_gpu=true).'

# 2. Install Blender 4.2 LTS
BLENDER_BIN = os.path.expanduser('~/blender/blender')
if not os.path.exists(BLENDER_BIN):
    subprocess.run(['wget', '-q', 'https://download.blender.org/release/Blender4.2/blender-4.2.0-linux-x64.tar.xz', '-O', '/tmp/blender.tar.xz'], check=True)
    subprocess.run(['mkdir', '-p', os.path.expanduser('~/blender')], check=True)
    subprocess.run(['tar', '-xf', '/tmp/blender.tar.xz', '-C', os.path.expanduser('~/blender'), '--strip-components=1'], check=True)

# 3. Download .blend
subprocess.run(['wget', '-q', BLEND_URL, '-O', '/tmp/scene.blend'], check=True)

# 4. Render Cycles GPU (256 sample + denoise), frame START-END
job = '/tmp/job.py'
open(job, 'w').write(f'''
import bpy
bpy.ops.wm.open_mainfile(filepath='/tmp/scene.blend')
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 256
scene.cycles.use_denoising = True
scene.cycles.device = 'GPU'
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'CUDA'
prefs.get_devices()
for dev in prefs.devices:
    dev.use = True
scene.render.resolution_x = {RES_X}
scene.render.resolution_y = {RES_Y}
scene.render.image_settings.file_format = 'PNG'
scene.frame_start = {START}; scene.frame_end = {END}
scene.render.filepath = '{OUT}/frame_'
bpy.ops.render.render(animation=True)
print('render_done')
''')
t0 = time.time()
r = subprocess.run([BLENDER_BIN, '-b', '--python', job], capture_output=True, text=True)
print(r.stdout[-800:])
assert r.returncode == 0, 'RENDER GAGAL: ' + r.stderr[-1000:]
subprocess.run(['ffmpeg', '-y', '-framerate', '24', '-i', f'{OUT}/frame_%04d.png',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', f'{OUT}/render.mp4'],
               check=True, capture_output=True)
print(f'SELESAI dalam {(time.time()-t0)/60:.1f} menit. Output: {OUT}/render.mp4')
