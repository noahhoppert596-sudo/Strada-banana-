#!/usr/bin/env python3
"""Schneidet ein fertiges TikTok-Video (1080x1920, 30 fps) aus einem Plan.

    python3 schnitt.py plan.json

Plan (JSON):
{
  "ausgabe": "fertig.mp4",
  "kennzeichnung": "Werbung · KI-generiert",   // kleines Etikett oben links, ganzes Video (leer = aus)
  "teile": [
    {"datei": "clip1.mp4", "start": 0, "dauer": 3, "text": "Hook-Text"},     // Videoclip (z. B. aus Google Flow)
    {"bild": "produkt.jpg", "dauer": 2.5, "text": "Text"},                 // Foto mit langsamem Zoom
    {"karte": "#ff6a1a", "dauer": 2, "titel": "Großer Text"}               // farbige Texttafel
  ]
}
Soundeffekte (automatisch, abschaltbar mit "sounds": false):
  Riser am Anfang · Whoosh bei jedem Übergang · Pop wenn Text erscheint · Tippen bei Titeln (Schreibmaschinen-Effekt)
  Pro Teil zusätzlich "effekt": "boom" | "pop" | "riser" | "whoosh" | "klick" (z. B. boom bei Überraschungen).
  "sound_lautstaerke": 0.55 (Standard), "start_riser": false schaltet den Riser am Anfang ab.
Pfade im Plan sind relativ zur Plan-Datei. Ton: Original-Ton der Clips, sonst Stille.
Musik am besten erst in der TikTok-App drunterlegen (lizenzierte Sounds).
"""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sounds

B, H, FPS = 1080, 1920, 30
FONT = "Inter"


def ass_zeit(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def ass_text(t):
    return t.replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", "\\N")


def ffmpeg(*args):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)


def hat_ton(datei):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", datei], capture_output=True, text=True)
    return bool(r.stdout.strip())


def teil_rendern(t, basis, ziel):
    d = float(t.get("dauer", 3))
    stille = ["-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=44100:cl=stereo"]
    norm = f"scale={B}:{H}:force_original_aspect_ratio=increase,crop={B}:{H},fps={FPS},format=yuv420p"
    enc = ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", "-t", str(d)]
    if "datei" in t:
        q = os.path.join(basis, t["datei"])
        ein = ["-ss", str(t.get("start", 0)), "-t", str(d), "-i", q]
        if hat_ton(q):
            ffmpeg(*ein, "-vf", norm, *enc, ziel)
        else:
            ffmpeg(*ein, *stille, "-map", "0:v", "-map", "1:a", "-vf", norm, *enc, ziel)
    elif "bild" in t:
        q = os.path.join(basis, t["bild"])
        n = int(d * FPS)
        zoom = f"scale={B*2}:{H*2}:force_original_aspect_ratio=increase,crop={B*2}:{H*2},zoompan=z='1+0.12*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={B}x{H}:fps={FPS},format=yuv420p"
        ffmpeg("-loop", "1", "-i", q, *stille, "-map", "0:v", "-map", "1:a", "-vf", zoom, *enc, ziel)
    elif "karte" in t:
        farbe = t["karte"].replace("#", "0x")
        ffmpeg("-f", "lavfi", "-i", f"color=c={farbe}:s={B}x{H}:r={FPS}:d={d}", *stille, "-map", "0:v", "-map", "1:a", "-vf", "format=yuv420p", *enc, ziel)
    else:
        sys.exit(f"Teil ohne datei/bild/karte: {t}")
    return d


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    plan_pfad = os.path.abspath(sys.argv[1])
    basis = os.path.dirname(plan_pfad)
    plan = json.load(open(plan_pfad, encoding="utf-8"))
    aus = os.path.join(basis, plan.get("ausgabe", "fertig.mp4"))

    with tempfile.TemporaryDirectory() as tmp:
        dateien, zeiten, t0 = [], [], 0.0
        for i, t in enumerate(plan["teile"]):
            z = os.path.join(tmp, f"t{i:02d}.mp4")
            d = teil_rendern(t, basis, z)
            dateien.append(z); zeiten.append((t0, t0 + d, t)); t0 += d
            print(f"  Teil {i+1}/{len(plan['teile'])} fertig")

        liste = os.path.join(tmp, "liste.txt")
        open(liste, "w").write("".join(f"file '{f}'\n" for f in dateien))
        roh = os.path.join(tmp, "roh.mp4")
        ffmpeg("-f", "concat", "-safe", "0", "-i", liste, "-c", "copy", roh)

        # Untertitel (ASS): Text unten-mittig mit Pop-Effekt, Titel groß in der Mitte, Etikett oben links
        ass = [
            "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {B}", f"PlayResY: {H}", "WrapStyle: 0", "",
            "[V4+ Styles]",
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
            f"Style: Text,{FONT},70,&H00FFFFFF,&H00FFFFFF,&H28000000,&H28000000,1,0,0,0,100,100,0,0,3,20,0,8,90,90,330,1",
            f"Style: Titel,{FONT},118,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,-2,0,1,0,0,5,90,90,0,1",
            f"Style: Etikett,{FONT},34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,3,14,0,7,44,44,150,1",
            "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
        ]
        pop = "{\\fad(80,0)\\fscx88\\fscy88\\t(0,140,\\fscx100\\fscy100)}"
        mit_sound = plan.get("sounds", True)
        ereignisse = []  # (Zeit, Samples) für die Soundeffekt-Spur
        for i, (a, e, t) in enumerate(zeiten):
            if t.get("text"):
                ass.append(f"Dialogue: 1,{ass_zeit(a)},{ass_zeit(e)},Text,,0,0,0,,{pop}{ass_text(t['text'])}")
                ereignisse.append((a + 0.02, sounds.pop()))
            if t.get("titel"):
                # Schreibmaschinen-Effekt: Buchstabe für Buchstabe, Rest unsichtbar (Layout springt nicht)
                txt = t["titel"]
                tipp = min(1.1, 0.035 * len(txt), (e - a) * 0.6)
                schritt = tipp / max(1, len(txt))
                for k in range(1, len(txt) + 1):
                    s0 = a + (k - 1) * schritt
                    s1 = a + k * schritt if k < len(txt) else e
                    sichtbar, rest = ass_text(txt[:k]), ass_text(txt[k:])
                    ass.append(f"Dialogue: 1,{ass_zeit(s0)},{ass_zeit(s1)},Titel,,0,0,0,,{sichtbar}{{\\alpha&HFF&}}{rest}")
                ereignisse.append((a, sounds.tippen(tipp)))
            if i > 0:
                ereignisse.append((a - 0.22, sounds.whoosh()))
            eff = t.get("effekt")
            if eff in sounds.EFFEKTE:
                x = sounds.EFFEKTE[eff]()
                ereignisse.append((a - (len(x) / sounds.SR if eff == "riser" else 0), x))
        if zeiten and plan.get("start_riser", True):
            r = sounds.riser(min(1.2, zeiten[0][1]))
            ereignisse.append((0, r))
        if plan.get("kennzeichnung"):
            ass.append(f"Dialogue: 2,{ass_zeit(0)},{ass_zeit(t0)},Etikett,,0,0,0,,{ass_text(plan['kennzeichnung'])}")
        ass_datei = os.path.join(tmp, "text.ass")
        open(ass_datei, "w", encoding="utf-8").write("\n".join(ass) + "\n")

        if mit_sound:
            sfx = os.path.join(tmp, "sfx.wav")
            sounds.spur(ereignisse, t0, sfx, float(plan.get("sound_lautstaerke", 0.55)))
            ffmpeg("-i", roh, "-i", sfx, "-filter_complex",
                   f"[0:v]ass={ass_datei}[v];[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]",
                   "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                   "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", aus)
        else:
            ffmpeg("-i", roh, "-vf", f"ass={ass_datei}", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                   "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", aus)
    print(f"Fertig: {aus}  ({t0:.1f} s)")


if __name__ == "__main__":
    main()
