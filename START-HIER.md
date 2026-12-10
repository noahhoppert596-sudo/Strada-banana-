# Start in 2 Tagen – Döner-Websites + TikTok

## Vorher (heute Abend, 1 Stunde)
- [ ] Branch `claude/keen-goodall-sb99qw` in `main` übernehmen → Vorschauseiten gehen live. 2–3 QR-Codes mit dem Handy testen.
- [ ] Repo lokal holen, `pip install qrcode`, in `doener/tools/seiten_bauen.py` bei **EDIT** Handynummer + Preise eintragen,
      dann `python3 doener/tools/laeden_suchen.py` und `python3 doener/tools/seiten_bauen.py --max-km 25`.
- [ ] Flyer (`doener/tools/ausgabe/flyer.html`) drucken – erstmal 8 Stück für Tag 1.
- [ ] Gewerbeanmeldung online beim Gewerbeamt Fulda anstoßen (Tätigkeit: Webdesign und Online-Marketing).

## Tag 1 – Döner-Läden (Nachmittag)
- [ ] 14:30–17:00: Route Innenstadt Fulda aus `doener/AKQUISE.md` (8 Läden). Gesprächsleitfaden steht dort.
- [ ] Nach jedem Laden in `laeden.csv` Status + Notiz eintragen.
- [ ] Abends: TikTok-Account „Websites für Betriebe in Osthessen“ anlegen und `tiktok/doener-videos/video3_serie_teil1.mp4` posten
      (Musik in der App drunter, Beschreibung: „Teil 1 – 32 Dönerläden ohne Website. Teil 2 morgen.“).

## Tag 2 – TikTok Shop vorbereiten + Döner-Runde 2
- [ ] Vormittag: zweiten TikTok-Account für eine Produkt-Nische anlegen (z. B. Hautpflege erklärt). `tiktok/shop/LEITFADEN.md` lesen.
- [ ] Im Affiliate-Marktplatz (sobald freigeschaltet) bzw. in der Shop-Suche 5 Produkte nach den Kriterien im Leitfaden notieren.
- [ ] 1 Video aus `tiktok/shop/skripte.md` (Format 1 oder 7) bauen: Flow-Clips + `python3 .claude/skills/video-schnitt/scripts/schnitt.py plan.json`. Posten mit KI-/Werbe-Kennzeichnung.
- [ ] Nachmittag: Döner-Runde 2 (Künzell, Petersberg – siehe `laeden.csv`) + Läden von Tag 1 mit „Chef nicht da“ nochmal.
- [ ] Abends: Döner-Video 1 oder 2 posten bzw. Teil 2 der Serie (ehrlich: wie viele Ja/Nein gesagt haben).

## Danach: jeden Tag
- 1 Website-Video + 1 Shop-Video posten (Formate wiederholen, die laufen).
- 3–5 Läden besuchen. Nach den Döner-Läden: Pizzerien, Friseure, Nagelstudios – `laeden_suchen.py` lässt sich dafür anpassen (Abfrage `cuisine` → z. B. `shop=hairdresser`).

## Was wo liegt
| Was | Datei |
|---|---|
| Döner-Vorlage | `doener/vorlage.html` · Demo: `doener/index.html` |
| Läden suchen / Seiten + Flyer bauen | `doener/tools/laeden_suchen.py` · `doener/tools/seiten_bauen.py` |
| Gesprächsleitfaden, Route, Einwände | `doener/AKQUISE.md` |
| Fertige TikTok-Videos (Website-Angebot) | `tiktok/doener-videos/*.mp4` |
| Website als Handy-Video aufnehmen | `node .claude/skills/video-schnitt/scripts/website_aufnahme.js <url> clip.mp4 16` |
| Video automatisch schneiden | `python3 .claude/skills/video-schnitt/scripts/schnitt.py plan.json` |
| TikTok-Shop-Leitfaden + Skripte | `tiktok/shop/LEITFADEN.md` · `tiktok/shop/skripte.md` · `tiktok/shop/beispiel_plan.json` |
