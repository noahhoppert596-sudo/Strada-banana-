---
name: video-schnitt
description: Schneidet kurze Hochkant-Videos (TikTok, Reels, Shorts, 1080x1920) aus Clips, Fotos, Texttafeln oder Website-Aufnahmen – mit Untertiteln, Schreibmaschinen-Titeln, Soundeffekten (Riser, Whoosh, Pop, Tippen, Boom) und Werbe-/KI-Kennzeichnung. Auch zum Analysieren von Referenzvideos (Einzelbilder + Transkript). Verwenden, wenn Noah ein Video geschnitten, bearbeitet, mit Sounds/Untertiteln versehen, aus Clips zusammengesetzt, aus einer Website aufgenommen oder ein Referenzvideo ausgewertet haben will.
---

# Video-Schnitt für Kurzvideos

Alles läuft lokal mit ffmpeg, Python (numpy) und Playwright. Skripte liegen in `scripts/` neben dieser Datei.

| Skript | Zweck |
|---|---|
| `scripts/schnitt.py plan.json` | Fertiges Video aus einem Plan (Clips, Fotos, Texttafeln, Untertitel, Sounds, Kennzeichnung) |
| `scripts/sounds.py` | Erzeugt die Soundeffekte selbst (keine Lizenzfragen, keine Downloads) |
| `node scripts/website_aufnahme.js <url> clip.mp4 16` | Website als Handy-Scroll-Video in 1080×1920 |

## Ablauf

1. **Material sichten.** Länge/Format jedes Clips mit `ffprobe` prüfen. Bei Referenzvideos: Abschnitt „Referenzvideo auswerten“.
2. **Plan schreiben** (JSON, Pfade relativ zur Plan-Datei):
   ```json
   {"ausgabe": "fertig.mp4", "kennzeichnung": "Werbung · KI-generiert",
    "teile": [
      {"karte": "#111111", "dauer": 2.4, "titel": "Hook in\nmax. 8 Wörtern"},
      {"datei": "clip.mp4", "start": 0, "dauer": 3, "text": "Untertitel"},
      {"bild": "foto.jpg", "dauer": 2.5, "text": "Foto mit langsamem Zoom"},
      {"karte": "#ff6a1a", "dauer": 3, "titel": "Call to Action", "effekt": "boom"}]}
   ```
   Optionen: `"sounds": false` · `"sound_lautstaerke": 0.55` · `"start_riser": false` · `"kennzeichnung": ""` (aus).
3. **Rendern:** `python3 scripts/schnitt.py plan.json`
4. **Prüfen, bevor es zu Noah geht** (Pflicht):
   - Kontaktbogen: `ffmpeg -i fertig.mp4 -vf "fps=1/1.6,scale=270:-1,tile=6x2" -frames:v 1 bogen.png` → ansehen: Text lesbar, nichts abgeschnitten, kein Text über wichtigem Bildinhalt.
   - Tonspur: `ffmpeg -i fertig.mp4 -filter_complex "showwavespic=s=1400x200" -frames:v 1 welle.png` → Effekte an den Schnitten sichtbar, nichts übersteuert (`volumedetect`: max_volume unter 0 dB).
5. Video mit `SendUserFile` schicken. Dazu sagen: Musik/Trend-Sound kommt erst in der App drunter (leise, damit die Effekte hörbar bleiben).

## Schnitt-Regeln (was ein Video gut macht)

- **Hook in den ersten 1,5 s:** großer Text + Bewegung + Riser. Eine Zahl im Hook hält länger („3 Gründe“, „32 Läden“).
- **Schnitt alle 2–4 s.** Keine Szene länger als 4 s ohne neuen Text oder neues Bild.
- **Gesamtlänge 12–25 s** für Reichweite. Ende mit klarer Handlung (Folgen, Link, Kommentar-Wort).
- **Ein Gedanke pro Untertitel**, max. ~8 Wörter, Zeilenumbruch mit `\n` selbst setzen.
- **Sichere Zonen bei TikTok:** unten ~25 % (Beschreibung, Buttons) und rechts ~15 % (Like/Kommentar) frei lassen.
  Darum stehen Untertitel oben (Kasten, ab y≈330), Titel mittig, Etikett oben links.
- **Untertitel immer mit dunklem Kasten** – über bewegtem Bild/Website ist Text ohne Kasten nicht lesbar.
- **Serien funktionieren:** „Teil 1 … Teil 2 folgt“ bringt Follower.

## Sound-Regeln (automatisch in schnitt.py)

| Moment | Sound |
|---|---|
| Anfang des Videos | Riser – baut Spannung auf |
| Text/Wort erscheint | Pop (bzw. Klick) |
| Überschrift/Titel | Tippen + Schreibmaschinen-Effekt (Buchstabe für Buchstabe) |
| Übergang zwischen Szenen | Whoosh / Swipe |
| Überraschung, Pointe, Preis, Call to Action | Boom (`"effekt": "boom"` am Teil) |

Nicht übertreiben: höchstens 1 Boom pro Video, 1–2 bei sehr langen. Weitere Effekte pro Teil: `pop`, `klick`, `whoosh`, `riser`
(ein `riser` als Effekt endet genau am Beginn des Teils – gut vor einer Enthüllung).

## Website aufnehmen

`node scripts/website_aufnahme.js <url> clip.mp4 16` – Handy-Ansicht (432×768 CSS-Pixel, Faktor 2,5), scrollt weich durch, 1080×1920.
Danach einzelne Abschnitte im Plan per `start`/`dauer` herausschneiden.
**Wichtig gelernt:** Playwrights `recordVideo` ignoriert den Skalierungsfaktor (Bild landet klein in der Ecke) – deshalb nutzt das
Skript den CDP-Screencast. Elemente mit Einblend-Animation (`.rv` o. ä.) erscheinen nur bei echtem Scrollen, nicht im Ganzseiten-Screenshot.

## Referenzvideo auswerten

1. Einzelbilder + Kontaktbogen:
   `ffmpeg -i ref.mp4 -vf "fps=1/2,scale=240:-1" f/%03d.jpg` und `ffmpeg -i f/%03d.jpg -vf tile=8x4 -frames:v 1 bogen.jpg` (Nummern mit `%03d`, sonst falsche Reihenfolge).
2. Ton transkribieren (`pip install faster-whisper`, Modell `small`, Sprache `de`). Audio vorher als 16-kHz-Mono-WAV mit ffmpeg
   und **als numpy-Array übergeben** (der Dateipfad-Weg scheitert hier an einer PyAV-Inkompatibilität):
   ```python
   import numpy as np, wave; from faster_whisper import WhisperModel
   w = wave.open("ref.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
   segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(a, language="de", vad_filter=True)
   ```
3. Aufbau notieren: Hook, Szenenlänge, Textstil, Sounds, Call to Action → daraus den eigenen Plan bauen.
   Format übernehmen ist ok – fremde Texte, Bilder oder Videos nicht 1:1 kopieren.

## Grenzen / Ehrlichkeit

- **Kennzeichnen:** Bezahlte/Provisions-Inhalte = „Werbung“. KI-Szenen = „KI-generiert“ + Schalter in der App.
- **Keine erfundenen Erfahrungsberichte** (KI-Person „das hat meine Haut verändert“), keine Fake-Vorher-Nachher, keine Heilversprechen.
  So etwas schneide ich nicht – stattdessen Produkt zeigen, erklären, Herstellerangaben, echte Bewertungen zusammenfassen.
- Musik nicht selbst einbauen (Lizenz) – Trend-Sound in der App.
