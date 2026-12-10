#!/usr/bin/env python3
"""Baut aus der Läden-Liste (laeden_suchen.py) für jeden Laden eine eigene
Vorschau-Seite aus doener/vorlage.html – plus einen druckbaren Flyer mit QR-Code.

Beispiele:
    python3 seiten_bauen.py --demo                  # nur die Beispielseite doener/index.html
    python3 seiten_bauen.py --max-km 25             # Vorschauseiten für alle Läden bis 25 km
    python3 seiten_bauen.py --slugs adana-fulda,troja-fulda

Ausgabe:
    doener/l/<slug>/index.html      Vorschauseite (mit Entwurfs-Hinweis, nicht für Google)
    doener/tools/ausgabe/flyer.html Flyer zum Ausdrucken (A6, 4 pro A4-Seite)
"""
import argparse, csv, html, json, os, re, urllib.parse

# ---- EDIT: deine Angaben ------------------------------------------------------
ANBIETER = "Webwerk Osthessen"
KONTAKT_URL = "https://noahhoppert596-sudo.github.io/Strada-banana-/studio/#kontakt"
BASIS_URL = "https://noahhoppert596-sudo.github.io/Strada-banana-/doener/l/"
DEIN_NAME = "Noah"                  # EDIT
DEINE_NUMMER = "0151 00000000"      # EDIT: eigene Handynummer für den Flyer
PREIS_EINMALIG = "390 €"            # EDIT
PREIS_MONAT = "19 €"                # EDIT
# --------------------------------------------------------------------------------

HIER = os.path.dirname(os.path.abspath(__file__))
DOENER = os.path.dirname(HIER)
TAGE = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]

KARTE = [
    {"name": "Döner & Dürüm", "items": [
        ["Döner im Brot", "Fladenbrot, Fleisch vom Spieß, Salat, Soße", 7.50],
        ["Dürüm", "Yufka-Rolle mit Fleisch, Salat, Soße", 8.50],
        ["Döner-Box", "Fleisch mit Pommes und Soße", 7.00],
        ["Lahmacun", "Türkische Pizza mit Salat, gerollt", 6.50],
        ["Lahmacun mit Döner", "Mit Fleisch vom Spieß", 8.50],
        ["Pide mit Käse & Sucuk", "Aus dem Ofen", 9.00],
    ]},
    {"name": "Teller", "items": [
        ["Döner-Teller", "Fleisch, Pommes oder Reis, Salat, Soße", 13.50],
        ["Iskender", "Fleisch auf Brotwürfeln, Tomatensoße, Joghurt, Butter", 15.00],
        ["Adana-Teller", "Hackfleischspieß vom Grill, Reis, Salat", 14.50],
        ["Falafel-Teller", "Mit Hummus, Salat und Brot", 12.00, 1],
    ]},
    {"name": "Vegetarisch", "items": [
        ["Falafel im Brot", "Hausgemachte Falafel, Salat, Soße", 7.00, 1],
        ["Halloumi-Dürüm", "Gegrillter Halloumi, Salat, Soße", 8.50, 1],
        ["Gemüse-Döner", "Gegrilltes Gemüse, Feta, Salat", 7.00, 1],
        ["Pommes", "Mit Ketchup oder Mayo", 4.00, 1],
    ]},
    {"name": "Getränke", "items": [
        ["Ayran", "0,25 l", 2.50],
        ["Softdrinks", "0,33 l Dose", 3.00],
        ["Wasser", "0,5 l", 2.50],
        ["Türkischer Tee", "Glas", 2.00],
    ]},
]
PIZZA = {"name": "Pizza", "items": [
    ["Pizza Margherita", "Tomaten, Käse", 9.00, 1],
    ["Pizza Döner", "Fleisch vom Spieß, Zwiebeln, Soße", 12.00],
    ["Pizza Sucuk", "Knoblauchwurst, Käse", 11.00],
    ["Pizza Salami", "Salami, Käse", 10.50],
]}


def tage_aus(von, bis=None):
    i = TAGE.index(von.title())
    if not bis:
        return [i]
    j = TAGE.index(bis.title())
    return list(range(i, j + 1)) if j >= i else list(range(i, 7)) + list(range(0, j + 1))


def oeffnungszeiten(text):
    """Einfache OSM-opening_hours in [[["11:00","23:00"]], …] (Mo–So). None, wenn unklar."""
    s = (text or "").strip()
    if not s:
        return None
    if s == "24/7":
        return [[["00:00", "24:00"]] for _ in range(7)]
    tok = re.compile(r"(?P<d>(?:Mo|Tu|We|Th|Fr|Sa|Su|PH))(?:\s*-\s*(?P<d2>Mo|Tu|We|Th|Fr|Sa|Su))?"
                     r"|(?P<a>\d{1,2}:\d{2})\s*-\s*(?P<b>\d{1,2}:\d{2})\+?|(?P<off>\b(?:off|closed)\b)", re.I)
    rest = tok.sub("", s)
    if re.search(r"[A-Za-z0-9]", rest):
        return None
    woche = [[] for _ in range(7)]
    tage, zeiten_seit_tagen, neu = None, False, True
    for m in tok.finditer(s):
        if m.group("d"):
            if zeiten_seit_tagen or tage is None:
                tage, zeiten_seit_tagen = [], False
            if m.group("d").upper() != "PH":
                tage += tage_aus(m.group("d"), m.group("d2"))
            neu = True
        elif m.group("a"):
            ziel = tage if tage is not None else list(range(7))
            if neu:  # spätere Regel überschreibt frühere
                for t in ziel:
                    woche[t] = []
                neu = False
            for t in ziel:
                woche[t].append([m.group("a").zfill(5), m.group("b").zfill(5)])
            zeiten_seit_tagen = True
        elif m.group("off"):
            for t in (tage or []):
                woche[t] = []
            zeiten_seit_tagen, neu = True, True
    return woche if any(woche) else None


def e(x):
    return html.escape(x or "", quote=True)


def seite(l, entwurf=True, img="../../img/"):
    v = open(os.path.join(DOENER, "vorlage.html"), encoding="utf-8").read()
    name, ort = l["name"].strip(), (l.get("ort") or "").strip()
    tel = re.sub(r"[^\d+]", "", l.get("telefon") or "")
    adresse = ", ".join(x for x in (l.get("strasse"), " ".join(y for y in (l.get("plz"), ort) if y)) if x)
    lat, lon = float(l["lat"]), float(l["lon"])
    route = f"https://www.google.com/maps/dir/?api=1&destination={lat},{lon}"
    pizza = "pizz" in (name + l.get("kueche", "")).lower()
    karte = KARTE[:1] + ([PIZZA] if pizza else []) + KARTE[1:]

    ico_tel = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
    ico_pin = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>'
    btn_tel = f'<a class="btn fire" href="tel:{tel}">{ico_tel} Jetzt anrufen</a>' if tel else ""
    btn_route = f'<a class="btn {"ghost" if tel else "fire"}" href="{route}" target="_blank" rel="noopener">{ico_pin} Route planen</a>'
    kontakt = []
    if adresse:
        kontakt.append(f'<a href="{route}" target="_blank" rel="noopener">📍 {e(adresse)}</a>')
    if tel:
        kontakt.append(f'<a href="tel:{tel}">📞 {e(l["telefon"])}</a>')
    d = 0.004
    iframe = (f'<iframe title="Karte" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?'
              f'bbox={lon-d*1.6},{lat-d},{lon+d*1.6},{lat+d}&amp;layer=mapnik&amp;marker={lat},{lon}"></iframe>')

    banner = (f'<div class="draft"><b>Entwurf</b> · Unverbindlicher Website-Vorschlag von {ANBIETER} für {e(name)} – '
              f'keine offizielle Seite des Betriebs. <a href="{KONTAKT_URL}">Gefällt sie Ihnen?</a></div>') if entwurf else ""
    ersatz = {
        "NAME": e(name),
        "NAME_KURZ": e(name if len(name) <= 18 else name.split()[0]),
        "NAME_LOGO": e(name),
        "ORT_TITEL": e(ort) if ort else "Döner &amp; mehr",
        "ORT_SATZ": f" in {e(ort)}" if ort else "",
        "EYEBROW": f"Döner &amp; Grill{' · ' + e(ort) if ort else ''}",
        "ROBOTS": '<meta name="robots" content="noindex,nofollow">' if entwurf else "",
        "ENTWURF": banner,
        "BTN_ANRUFEN": btn_tel or btn_route,
        "BTN_ROUTE": btn_route if tel else "",
        "ADRESSE_HERO": f'<div class="addr rv">{ico_pin.replace("<svg ", "<svg width=16 height=16 ")} {e(adresse)}</div>' if adresse else "",
        "TICKER_EXTRA": "<span>Pizza</span><span><b>✦</b></span>" if pizza else "",
        "KARTE_HINWEIS": ("Beispiel-Speisekarte – wird mit Ihren echten Gerichten und Preisen ersetzt." if entwurf
                          else "Alle Preise inkl. MwSt. Allergene und Zusatzstoffe auf Nachfrage."),
        "KONTAKT": "\n        ".join(kontakt),
        "KARTE_IFRAME": iframe,
        "FUSS_HINWEIS": f'Website-Entwurf: <a href="{KONTAKT_URL}">{ANBIETER}</a>' if entwurf else "Karte © OpenStreetMap-Mitwirkende",
        "BAR_BUTTONS": (btn_tel.replace("Jetzt anrufen", "Anrufen") + btn_route.replace("Route planen", "Route")) if tel else btn_route + '<a class="btn ghost" href="#karte">Speisekarte</a>',
        "HOURS_JSON": json.dumps(oeffnungszeiten(l.get("oeffnungszeiten"))),
        "MENU_JSON": json.dumps(karte, ensure_ascii=False),
        "PHONE_JSON": json.dumps(tel or None),
        "IMG": img,
        "GOOGLE_URL": "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(" ".join(x for x in (name, adresse or ort) if x)),
        "TESTMODUS": "true",  # Vorbestellung wird nicht gesendet – für echte Kunden später an Telefon/WhatsApp/E-Mail anbinden
    }
    for k, wert in ersatz.items():
        v = v.replace("{{" + k + "}}", wert)
    assert "{{" not in v, re.findall(r"\{\{\w+\}\}", v)
    return v


def flyer(laeden):
    import qrcode, qrcode.image.svg
    karten = []
    for l in laeden:
        url = BASIS_URL + l["slug"] + "/"
        qr = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1).to_string(encoding="unicode")
        karten.append(f"""<div class="k"><div class="t">Für <b>{e(l['name'])}</b></div>
<h2>Ihre Website ist schon fertig.</h2>
<p>Ich habe Ihnen eine Seite gebaut – mit Speisekarte, Öffnungszeiten und Anruf-Knopf. Einfach scannen und ansehen:</p>
<div class="qr">{qr}</div><div class="u">{e(url.replace('https://', ''))}</div>
<div class="f"><b>{PREIS_EINMALIG}</b> einmalig · <b>{PREIS_MONAT}</b>/Monat inkl. Hosting &amp; Änderungen<br>
{e(DEIN_NAME)} · {ANBIETER} · {e(DEINE_NUMMER)}</div></div>""")
    return f"""<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Flyer</title><style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:Inter,Arial,sans-serif;color:#16110d}}
.s{{width:210mm;height:297mm;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;page-break-after:always}}
.k{{border:1px dashed #bbb;padding:10mm;display:flex;flex-direction:column;gap:3mm}}
.t{{font-size:10pt;color:#a0522d}}h2{{font-size:20pt;line-height:1.05}}p{{font-size:10pt}}
.qr{{width:42mm;height:42mm;margin:2mm auto 0}}.qr svg{{width:100%;height:100%}}.u{{font-size:7pt;text-align:center;word-break:break-all;color:#555}}
.f{{margin-top:auto;font-size:9pt;border-top:2px solid #ff6a1a;padding-top:3mm}}</style></head><body>
{''.join('<div class="s">' + ''.join(karten[i:i+4]) + '</div>' for i in range(0, len(karten), 4))}
</body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default=os.path.join(HIER, "daten", "laeden.csv"))
    ap.add_argument("--max-km", type=float)
    ap.add_argument("--slugs", help="kommagetrennte Slugs aus der CSV")
    ap.add_argument("--demo", action="store_true", help="nur die Beispielseite doener/index.html bauen")
    a = ap.parse_args()

    if a.demo:
        demo = {"name": "Spieß & Glut", "ort": "Fulda", "strasse": "Musterstraße 1", "plz": "36037", "telefon": "",
                "oeffnungszeiten": "Mo-Th 11:00-23:00; Fr,Sa 11:00-02:00; Su 12:00-23:00",
                "kueche": "kebab;pizza", "lat": 50.5536, "lon": 9.6766}
        html_ = seite(demo, entwurf=False, img="img/").replace(
            "</footer>", "</footer>\n<!-- Fiktiver Beispielbetrieb – Demo von Webwerk Osthessen -->")
        open(os.path.join(DOENER, "index.html"), "w", encoding="utf-8").write(html_)
        print("Beispielseite → doener/index.html")
        return

    with open(a.csv, encoding="utf-8-sig") as f:
        laeden = list(csv.DictReader(f, delimiter=";"))
    if a.slugs:
        wahl = set(a.slugs.split(","))
        laeden = [l for l in laeden if l["slug"] in wahl]
    elif a.max_km is not None:
        laeden = [l for l in laeden if float(l["km"]) <= a.max_km]
    else:
        ap.error("--max-km, --slugs oder --demo angeben")
    for l in laeden:
        ziel = os.path.join(DOENER, "l", l["slug"])
        os.makedirs(ziel, exist_ok=True)
        open(os.path.join(ziel, "index.html"), "w", encoding="utf-8").write(seite(l))
    os.makedirs(os.path.join(HIER, "ausgabe"), exist_ok=True)
    open(os.path.join(HIER, "ausgabe", "flyer.html"), "w", encoding="utf-8").write(flyer(laeden))
    print(f"{len(laeden)} Vorschauseiten → doener/l/…  ·  Flyer → doener/tools/ausgabe/flyer.html")


if __name__ == "__main__":
    main()
