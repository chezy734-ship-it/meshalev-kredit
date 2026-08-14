# משלב קרדיט — AudioCraft Pro

![banner](docs/banner.svg)

**גרסה 0.7** | Windows 10/11 (64-bit) | Python 3.9+

עורך קרדיטים אוטומטי לקבצי שמע: משלב קטעי קרדיט (Credit/Bumper) בתחילת שיעור, באמצעו או בסופו — בעיבוד מרובה קבצים, בכל הפורמטים הפופולריים, עם הטמעת תמונת כיסוי וייצוא ללא איבוד איכות.

---

## 📥 הורדה והתקנה

| קובץ | קישור |
|---|---|
| `AudioCraftPro.exe` | [הורדה ישירה](https://github.com/chezy734-ship-it/meshalev-kredit/raw/main/dist/AudioCraftPro.exe) |

> ⚠️ **FFmpeg:** ה-FFmpeg (164MB) **לא** כלול ב-GitHub בגלל מגבלת גודל קבצים — הורידו מ-https://www.gyan.dev/ffmpeg/builds/ (`ffmpeg-release-essentials.zip`) והניחו את `ffmpeg.exe` ו-`ffprobe.exe` **לצד קובץ ה-EXE** (התוכנה מזהה אותם אוטומטית, בלי צורך ב-PATH). `theme.html` חייב גם הוא להיות לצד ה-EXE.

---

## 💻 דרישות מערכת

| דרישה | גרסה |
|---|---|
| מערכת הפעלה | Windows 10 / 11 (64-bit) |
| Python | 3.9+ (לא נדרש בגרסת EXE) |
| RAM | 4 GB |
| אחסון | 200 MB פנויים |

---

## 🛠️ התקנה מהקוד

1. התקינו Python מ-https://www.python.org/downloads/ (סמנו **"Add Python to PATH"**)
2. התקינו FFmpeg (ראו למעלה) — או הריצו `add_ffmpeg_to_path.bat` כ-Administrator
3. התקינו ספריות:

```bash
pip install pydub pygame mutagen Pillow
```

4. הפעלה:

```bash
python audio_craft_pro.py
```

---

## 📖 מדריך שימוש

### שלב א' — קבצי שמע
לחצו **"📂 הוסף קבצים"** או **"📁 הוסף תיקיה"**, או גררו לאזור הגרירה.

### שלב ב' — קרדיטים
לשונית **קרדיטים** → **➕ הוסף** → הגדירו מיקום, זמן, קובץ ועוצמה.

| מיקום | תיאור |
|---|---|
| 🟢 התחלה | יוכנס בתחילת הקובץ |
| 🔵 אמצע | יוכנס בזמן שתגדירו |
| 🔴 סוף | יוכנס בסיום הקובץ |

### שלב ג' — ייצוא
לשונית **ייצוא** → בחרו תיקייה ופורמט → **"🚀 התחל עיבוד"**.

---

## ✨ יכולות

- ✅ שילוב קרדיט בהתחלה / סוף / נקודות זמן מוגדרות
- ✅ עיבוד מרובה קבצים בבת אחת (Batch)
- ✅ תמיכה ב-MP3, WAV, FLAC, AAC, OGG, M4A, WMA, OPUS
- ✅ ייצוא בכל פורמט ללא איבוד איכות
- ✅ הטמעת תמונת כיסוי (Cover Art) — MP3/FLAC/M4A
- ✅ יבוא עיצוב מ-HTML חיצוני (`theme.html`)
- ✅ ממשק עברי מלא, מותאם RTL

---

## 🔨 קמפול ל-EXE

```bash
pip install pyinstaller

# קובץ יחיד:
pyinstaller --onefile --windowed --name "AudioCraftPro" audio_craft_pro.py

# עם FFmpeg מובנה (מומלץ להפצה):
pyinstaller --onefile --windowed --name "AudioCraftPro" ^
  --add-binary "C:\ffmpeg\bin\ffmpeg.exe;." ^
  --add-binary "C:\ffmpeg\bin\ffprobe.exe;." ^
  audio_craft_pro.py

# תיקיית קבצים (מומלץ לפיתוח — הפעלה מהירה יותר):
pyinstaller --onedir --windowed --name "AudioCraftPro" audio_craft_pro.py
```

> 💡 `--onedir` = הפעלה מהירה יותר ועדכונים קלים; `--onefile` = הפצה נוחה יותר.

### יצירת מתקין עם Inno Setup
הפרויקט כולל את `AudioCraftPro_Setup.iss` — פותחים ב-[Inno Setup](https://jrsoftware.org/isinfo.php), בודקים נתיבים (dist, ffmpeg, theme.html) ובונים: התוצאה `installer_output\AudioCraftPro_v0.4_Setup.exe` — כולל הכל: EXE + ספריות + FFmpeg + theme.html + קיצור דרך + הסרת התקנה.

---

## ❓ פתרון בעיות

| בעיה | פתרון |
|---|---|
| "pydub לא מותקן" | `pip install pydub` |
| "FFmpeg לא נמצא" | הריצו `add_ffmpeg_to_path.bat` כ-Admin, או הניחו `ffmpeg.exe` לצד ה-EXE |
| קובץ M4A/AAC לא נטען | M4A דורש FFmpeg — ודאו שהוא מותקן ומוגדר |
| תמונה לא מוטמעת | `pip install mutagen` — WAV לא תומך בתמונות |
| הממשק לא נראה נכון | ודאו ש-`theme.html` לצד `audio_craft_pro.py` / ה-EXE |

---

## 📦 פקודות מהירות

```bash
pip install -r requirements.txt
python audio_craft_pro.py
```

*AudioCraft Pro v0.7 | Python 3.9+ | Windows 10/11*

---

## 🔄 מה היה לפני ומה שופר

**לפני (הגרסה המקורית):** גרסה 0.7 — שילוב קרדיטים (Credit/Bumper) בקבצי שמע: עיבוד מרובה קבצים, כל הפורמטים הפופולריים, הטמעת תמונת כיסוי, עיצוב מ-HTML (`theme.html`).

**מה שופר בגרסה הנוכחית:**
- הקוד עבר ריפקטורינג ושכתוב (ניהול FFmpeg מקומי לצד ה-EXE, טיפול במטא-דאטה דרך Mutagen, Cover Art)
- נוספו בדיקות אוטומטיות (`tests/test_audio_craft.py`)
- נוסף קובץ `AudioCraftPro.spec` + קובץ Inno Setup (`AudioCraftPro_Setup.iss`) + תרגום עברי (`Hebrew.isl`)
- נבנה ופורסם EXE מוכן (AudioCraftPro.exe) ב-`dist/` — עם הנחיות הורדת FFmpeg ב-README
- נוסף רישיון + README מפורט בעברית עם באנר וקישור הורדה
