#!/usr/bin/env python3
"""QC keras untuk video tim — gagal = exit 1. Output skrip ini adalah BUKTI QC (lampirkan, bukan klaim).

Pakai:
  python3 qc-video.py <video.mp4> <manifest.yaml>
  python3 qc-video.py --pre-render <manifest.yaml>   # gerbang sebelum render (status + hash naskah saja)

Manifest = sumber kebenaran per video (lihat manifest-template.yaml). Render DITOLAK kalau
status VOID atau hash naskah tidak sama dengan naskah terkunci.

Cek:
  1. manifest status CURRENT (VOID -> GAGAL)
  2. sha256 script_file == script_hash (beda -> GAGAL)
  3. slide statis: beda frame rata-rata (sampel 2 fps) di bawah ambang selama
     > max_static_seconds -> GAGAL. (freezedetect tidak dipakai: grain/partikel
     membuat slide statis lolos — terverifikasi di Cambyses v8.)
  4. silencedetect: jeda hening > max_silence_seconds -> GAGAL
  5. loudnorm: loudness dalam +-1 LU target, true peak <= batas -> selain itu GAGAL
  6. contact sheet 2 fps (bukti visual, interstitial 1 detik terlihat)
  7. Whisper: bahasa terdeteksi == language manifest; WER vs naskah <= wer_max -> selain itu GAGAL.
     Whisper tidak tersedia = GAGAL keras (cek tidak jalan bukan berarti lolos).
"""
import hashlib
import json
import os
import re
import subprocess
import sys


def parse_manifest(path):
    """Parser YAML datar minimal (key: value, key: [a, b], angka, string) — tanpa dependensi."""
    data = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.split("#", 1)[0].rstrip()
            if not line.strip() or ":" not in line:
                continue
            key, _, val = line.partition(":")
            key, val = key.strip(), val.strip()
            if val.startswith("[") and val.endswith("]"):
                data[key] = [v.strip().strip("\"'") for v in val[1:-1].split(",") if v.strip()]
            elif re.fullmatch(r"-?\d+", val):
                data[key] = int(val)
            elif re.fullmatch(r"-?\d+\.\d+", val):
                data[key] = float(val)
            else:
                data[key] = val.strip("\"'")
    return data


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def norm_words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def wer(ref, hyp):
    r, h = norm_words(ref), norm_words(hyp)
    if not r:
        return 1.0
    # Levenshtein kata
    dp = list(range(len(h) + 1))
    for i, rw in enumerate(r, 1):
        prev, dp[0] = dp[0], i
        for j, hw in enumerate(h, 1):
            cur = dp[j]
            dp[j] = min(dp[j] + 1, dp[j - 1] + 1, prev + (rw != hw))
            prev = cur
    return dp[len(h)] / len(r)


def main():
    args = sys.argv[1:]
    pre_render = "--pre-render" in args
    args = [a for a in args if a != "--pre-render"]
    if pre_render and len(args) != 1 or not pre_render and len(args) != 2:
        print(__doc__)
        return 2
    manifest_path = args[-1]
    video = None if pre_render else args[0]
    m = parse_manifest(manifest_path)
    base = os.path.dirname(os.path.abspath(manifest_path))
    fails = []

    def check(name, ok, detail=""):
        print(f"[{'LOLOS' if ok else 'GAGAL'}] {name}" + (f" — {detail}" if detail else ""))
        if not ok:
            fails.append(name)

    print(f"== QC {m.get('title', video or manifest_path)} ==")
    # 1. status
    check("status CURRENT", m.get("status") == "CURRENT", f"status={m.get('status')}")
    # 2. hash naskah
    sf = m.get("script_file")
    if sf:
        p = sf if os.path.isabs(sf) else os.path.join(base, sf)
        if os.path.exists(p):
            got = sha256_file(p)
            check("hash naskah cocok", got == m.get("script_hash"), f"manifest={str(m.get('script_hash'))[:12]} file={got[:12]}")
        else:
            check("hash naskah cocok", False, f"script_file tidak ada: {p}")
    if pre_render:
        print("HASIL:", "GAGAL" if fails else "LOLOS (gerbang pra-render)")
        return 1 if fails else 0

    max_static = float(m.get("max_static_seconds", 3))
    max_silence = float(m.get("max_silence_seconds", 0.4))
    # 3. slide statis (beda frame; freezedetect lolos oleh grain — lihat docstring)
    try:
        import numpy as np
        W, H, FPS = 64, 114, 2
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={FPS},scale={W}:{H},format=gray",
             "-f", "rawvideo", "-"], capture_output=True).stdout
        n = len(raw) // (W * H)
        frames = np.frombuffer(raw[:n * W * H], dtype=np.uint8).reshape(n, W * H).astype(np.int16)
        diffs = np.abs(np.diff(frames, axis=0)).mean(axis=1)
        runs, start = [], None
        for i, d in enumerate(diffs):
            if d < 2.0 and start is None:
                start = i
            if (d >= 2.0 or i == len(diffs) - 1) and start is not None:
                end = i if d >= 2.0 else i + 1
                if (end - start) / FPS > max_static:
                    runs.append(f"{start / FPS:.1f}-{end / FPS:.1f}s")
                start = None
        check(f"tidak ada slide statis > {max_static}s", not runs,
              f"{len(runs)} rentang statis: {', '.join(runs[:5])}" if runs else "")
    except ImportError:
        check("numpy tersedia (cek slide statis)", False, "numpy tidak terpasang — cek TIDAK jalan")
    # 4. jeda hening
    _, out = run(["ffmpeg", "-i", video, "-af", f"silencedetect=noise=-35dB:d={max_silence}", "-vn", "-f", "null", "-"])
    silences = re.findall(r"silence_duration: ([\d.]+)", out)
    check(f"tidak ada jeda hening > {max_silence}s", not silences,
          f"{len(silences)} jeda: {', '.join(silences[:5])}s" if silences else "")
    # 5. loudness
    _, out = run(["ffmpeg", "-i", video, "-af", "loudnorm=print_format=json", "-vn", "-f", "null", "-"])
    mj = re.search(r"\{\s*\"input_i\".*?\}", out, re.S)
    if mj:
        d = json.loads(mj.group(0))
        li, tp = float(d["input_i"]), float(d["input_tp"])
        target = float(m.get("loudness_target_lufs", -14))
        tp_max = float(m.get("true_peak_max_dbtp", -1))
        check(f"loudness {target} LUFS +-1", abs(li - target) <= 1.0, f"terukur {li} LUFS")
        check(f"true peak <= {tp_max} dBTP", tp <= tp_max, f"terukur {tp} dBTP")
    else:
        check("loudness terukur", False, "loudnorm tidak menghasilkan JSON")
    # 6. contact sheet (bukti)
    sheet = os.path.splitext(video)[0] + "-sheet.png"
    rc, _ = run(["ffmpeg", "-y", "-i", video, "-vf", "fps=2,scale=270:-1,tile=8x8", "-frames:v", "1", sheet])
    check("contact sheet 2fps dibuat", rc == 0 and os.path.exists(sheet), sheet)
    # 7. Whisper: bahasa + WER
    deps = os.path.expanduser("~/.cache/video-motion-media/whisper-python-deps")
    if os.path.isdir(deps) and deps not in sys.path:
        sys.path.insert(0, deps)
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        check("Whisper tersedia", False, "faster-whisper tidak terpasang — cek bahasa/WER TIDAK jalan")
        print("HASIL:", "GAGAL" if fails else "LOLOS")
        return 1 if fails else 0
    model_path = os.environ.get("WHISPER_MODEL") or os.path.expanduser(
        "~/.cache/video-motion-media/models/whisper-medium")
    if not os.path.isdir(model_path):
        model_path = "medium"
    model = WhisperModel(model_path, device="cpu", compute_type="int8",
                         local_files_only=os.path.isdir(model_path))
    segments, info = model.transcribe(video, word_timestamps=False)
    transcript = " ".join(s.text for s in segments).strip()
    check(f"bahasa terdeteksi == {m.get('language')}", info.language == m.get("language"),
          f"terdeteksi {info.language} ({info.language_probability:.3f})")
    stf = m.get("spoken_text_file")
    if stf:
        p = stf if os.path.isabs(stf) else os.path.join(base, stf)
        if os.path.exists(p):
            ref = open(p, encoding="utf-8").read()
            w = wer(ref, transcript)
            check(f"WER <= {m.get('wer_max', 0.10)}", w <= float(m.get("wer_max", 0.10)), f"WER {w:.3f}")
        else:
            check("spoken_text_file ada", False, p)
    print("transkrip:", transcript[:300])
    print("HASIL:", "GAGAL — " + ", ".join(fails) if fails else "LOLOS semua cek")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
