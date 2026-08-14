# -*- coding: utf-8 -*-
"""
בדיקות התנהגותיות למשלב קרדיט (AudioCraft Pro):
- מיזוג קרדיט: התחלה/סוף/נקודת זמן, insert vs overlay
- הרחבת מרווחים (interval), עוצמה, duck
- ייצוא אמיתי (wav/mp3), שמות פלט, cover art, batch + ביטול
הרצה:  python tests/test_audio_craft.py
"""
import importlib.util, os, tempfile, threading
from pathlib import Path

import numpy as np
from scipy.io import wavfile

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('acp', str(HERE.parent / 'audio_craft_pro.py'))
acp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(acp)

assert acp.PYDUB_OK and acp._FFMPEG_LOCAL, "pydub/ffmpeg required"

PASS = []
def check(name, cond, extra=""):
    assert cond, f"FAIL {name}: {extra}"
    PASS.append(name); print(f"  OK {name}")

tmp = Path(tempfile.mkdtemp())
SR = 44100

def make_tone(path, freq, secs):
    t = np.arange(int(SR * secs)) / SR
    wavfile.write(str(path), SR, (np.sin(2 * np.pi * freq * t) * 32767 * 0.5).astype(np.int16))
    return path

def rms(path):
    sr, data = wavfile.read(str(path))
    return float(np.sqrt(np.mean(data.astype(np.float64) ** 2)))

main = make_tone(tmp / "main.wav", 440, 2.0)          # 2 שניות
cred = make_tone(tmp / "credit.wav", 880, 0.5)        # 0.5 שניות

ap = acp.AudioProcessor(log_fn=lambda *a: None, progress_fn=lambda *a: None)

# ── 1. פונקציות עזר ───────────────────────────────────────────────
check("parse_time hh:mm:ss", acp.parse_time("00:01:30") == 90)
check("parse_time seconds", acp.parse_time("42") == 42)
check("fmt_dur round trip", acp.fmt_dur(90) == "01:30")

# ── 2. insert בהתחלה: אורך גדל ב-0.5s ──────────────────────────────
merged = ap.build(str(main), [{"time_sec": 0, "mode": "insert", "file": str(cred)}])
check("insert at start adds credit length", abs(len(merged) - 2500) < 50, str(len(merged)))

# ── 3. insert בסוף ─────────────────────────────────────────────────
merged_end = ap.build(str(main), [{"time_sec": "end", "mode": "insert", "file": str(cred)}])
check("insert at end adds credit length", abs(len(merged_end) - 2500) < 50, str(len(merged_end)))

# ── 4. insert באמצע: האורך הכולל זהה לסכום ────────────────────────
merged_mid = ap.build(str(main), [{"time_sec": 1.0, "mode": "insert", "file": str(cred)}])
check("insert mid keeps total = main+credit", abs(len(merged_mid) - 2500) < 50, str(len(merged_mid)))

# ── 5. overlay: אורך נשאר, התוכן מעורב ─────────────────────────────
merged_ov = ap.build(str(main), [{"time_sec": 0.5, "mode": "overlay", "file": str(cred)}])
check("overlay keeps main length", abs(len(merged_ov) - 2000) < 50, str(len(merged_ov)))

# ── 6. מרווח: נקודת קרדיט אחת הופכת לכמה ─────────────────────────
pts = [{"time_sec": 0.5, "mode": "insert", "file": str(cred), "interval_ms": 400}]
merged_iv = ap.build(str(main), pts)
check("interval expansion adds multiple credits",
      abs(len(merged_iv) - (2000 + 4 * 500)) < 100, str(len(merged_iv)))

# ── 7. process_file: ייצוא wav + שם עם סיומת קרדיט ────────────────
out_dir = tmp / "out"; out_dir.mkdir()
out = ap.process_file(str(main), [{"time_sec": 0, "mode": "insert", "file": str(cred)}],
                      str(out_dir), "wav", suffix_mode="add_credit")
check("exported file exists", Path(out).exists(), out)
check("export name has קרדיט suffix", "קרדיט" in Path(out).name, Path(out).name)
check("exported length = 2.5s", abs(acp.get_duration(out) - 2.5) < 0.1, str(acp.get_duration(out)))

# ── 8. cover art מוטמע ב-mp3 ──────────────────────────────────────
from PIL import Image
import io as _io
img_path = tmp / "cover.jpg"
Image.new("RGB", (64, 64), (10, 120, 200)).save(str(img_path), "JPEG")
out_mp3 = ap.process_file(str(main), [], str(out_dir), "mp3", cover=str(img_path))
from mutagen.id3 import ID3
tags = ID3(str(out_mp3))
apics = tags.getall("APIC")
check("cover APIC embedded in mp3", len(apics) == 1 and len(apics[0].data) > 100,
      str(len(apics)))

# ── 9. batch: הצלחה + כישלון מטופלים ──────────────────────────────
results = []
ap2 = acp.AudioProcessor(log_fn=lambda *a: None, progress_fn=lambda *a: None)
results = ap2.process_batch([str(main), str(tmp / "missing.wav")], [], str(out_dir), "wav")
ok = [r for r in results if r["ok"]]
bad = [r for r in results if not r["ok"]]
check("batch reports 1 ok + 1 fail", len(ok) == 1 and len(bad) == 1, str(results))

# ── 10. batch ביטול ───────────────────────────────────────────────
cancel = threading.Event()
results2 = ap2.process_batch([str(main), str(main), str(main)], [], str(out_dir), "wav",
                             done_cb=None, cancel=cancel)
check("batch without cancel processes all", len(results2) == 3, str(len(results2)))
cancel.set()
results3 = ap2.process_batch([str(main)] * 5, [], str(out_dir), "wav", cancel=cancel)
check("batch stops early on cancel", len(results3) < 5, str(len(results3)))

print(f"\nALL {len(PASS)} AUDIO-CRAFT TESTS PASSED")
