# Strada Banana – Beach Bar Koh Phangan

Demo-Website einer fiktiven Strandbar in Thailand (Koh Phangan).

- Lade-Screen + Entsperr-Intro mit Code-Tastenfeld
- Realistischer 3D-Cocktail (Three.js), der sich beim Scrollen füllt, während die Sonne untergeht
- Karte mit Test-Warenkorb und Checkout (keine echte Zahlung)
- Fotos: Unsplash (Unsplash-Lizenz)

Live: https://noahhoppert596-sudo.github.io/Strada-banana-/

---

# Weitere Websites in diesem Repo

## KANTHAUS Bau – Baufirma (Demo)
Fiktive Baufirma aus Fulda. Beim Scrollen baut sich eine Stadtvilla in Echtzeit-3D (Three.js) auf – Fundament, Mauern, Gerüst, Kran, Fassade, Pool, Licht. Preise + Test-Warenkorb.

Live: https://noahhoppert596-sudo.github.io/Strada-banana-/kanthaus/

## HILLTOP SAMUI – Villa auf Koh Samui (Konzept-Demo)
Scroll-Tour durch die Villa von außen nach innen (17 Stationen), Sprachen DE / EN / IT / 中文, Buchung mit Extras im Testmodus.
Fotos aus dem Airbnb-Inserat der Villa. Kein offizielles Angebot.

Live: https://noahhoppert596-sudo.github.io/Strada-banana-/hilltop-samui/

## Webwerk Osthessen – Portfolio
Eigene Portfolio-Seite mit Arbeiten, Branchen-Vorlagen, Ablauf, Preisen und Kontakt. Name, Kontakt und Impressum sind noch Platzhalter.

Live: https://noahhoppert596-sudo.github.io/Strada-banana-/studio/

## Demo-Vorlage für Kunden
Eine Vorlage, vier Branchen (Bau, Gastro, Hotel, Beauty). Per Link personalisiert:
`demo/?n=gastro&name=Gasthaus%20zur%20Linde&ort=Bad%20Hersfeld&tel=06621%20000000`
Parameter: `n`, `name`, `ort`, `tel`, `str`, `farbe` (Hex ohne #), `von`. Fotos: Unsplash.

Live: https://noahhoppert596-sudo.github.io/Strada-banana-/demo/

## Döner-Vorlage – Websites für Imbisse (Akquise-Werkzeug)
Vorlage für Döner-/Kebab-Läden mit echten Fotos (Pexels), Glutfunken und Hitzeflimmern, Scroll-Geschichte „Vom Spieß in deine Hand“, Fotogalerie, Speisekarte mit Vorbestellung (Test-Warenkorb), FAQ, Live-Status „Jetzt geöffnet“, Öffnungszeiten, Karte und Anruf-Leiste am Handy.

- `doener/tools/laeden_suchen.py` – sucht Läden ohne Website aus OpenStreetMap (Standard: 100 km um Fulda) → `doener/tools/daten/laeden.csv`
- `doener/tools/seiten_bauen.py` – baut pro Laden eine Vorschauseite (`doener/l/<name>/`, mit Entwurfs-Hinweis, nicht für Google) und Flyer mit QR-Code
- Eigene Angaben (Telefon, Preise) oben in `seiten_bauen.py` bei „EDIT“ eintragen

Live (fiktiver Beispielbetrieb): https://noahhoppert596-sudo.github.io/Strada-banana-/doener/

## TikTok-Werkzeuge
- `.claude/skills/video-schnitt/scripts/schnitt.py` – schneidet Clips, Fotos und Texttafeln zu einem fertigen 9:16-Video mit Untertiteln, Kennzeichnung und automatischen Soundeffekten (`.claude/skills/video-schnitt/scripts/sounds.py`)
- `.claude/skills/video-schnitt/scripts/website_aufnahme.js` – nimmt eine Website als Handy-Scroll-Video auf (1080×1920)
- `tiktok/doener-videos/` – 3 fertige Videos fürs Website-Angebot
- `tiktok/shop/` – Leitfaden, Skripte und Beispiel-Plan für TikTok-Shop-Affiliate

Der 2-Tage-Startplan steht in `START-HIER.md`.
