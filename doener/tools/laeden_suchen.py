#!/usr/bin/env python3
"""Sucht Döner-/Kebab-Läden aus OpenStreetMap im Umkreis eines Ortes
und schreibt eine Liste der Läden OHNE eingetragene Website als CSV.

Beispiel:
    python3 laeden_suchen.py                       # 100 km um Fulda
    python3 laeden_suchen.py --km 40 --lat 50.87 --lon 9.70   # 40 km um Bad Hersfeld

Wichtig: "keine Website in OpenStreetMap" heißt nicht sicher "keine Website".
Vor dem Besuch kurz über den Link in der Spalte google_check prüfen.
Daten: © OpenStreetMap-Mitwirkende, ODbL.
"""
import argparse, csv, json, math, os, re, sys, unicodedata, urllib.parse, urllib.request

SERVER = [
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
    "https://overpass-api.de/api/interpreter",
]
HIER = os.path.dirname(os.path.abspath(__file__))


def km(lat1, lon1, lat2, lon2):
    p = math.radians
    a = math.sin(p(lat2 - lat1) / 2) ** 2 + math.cos(p(lat1)) * math.cos(p(lat2)) * math.sin(p(lon2 - lon1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(a))


def slug(text):
    t = text.replace("ß", "ss").replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("Ä", "ae").replace("Ö", "oe").replace("Ü", "ue")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def laden(lat, lon, radius_km):
    q = f'[out:json][timeout:120];nwr(around:{int(radius_km*1000)},{lat},{lon})["cuisine"~"kebab"];out tags center;'
    for url in SERVER:
        try:
            req = urllib.request.Request(url + "?" + urllib.parse.urlencode({"data": q}), headers={"User-Agent": "doener-vorlage/1.0"})
            with urllib.request.urlopen(req, timeout=200) as r:
                return json.load(r)["elements"]
        except Exception as e:  # nächsten Server versuchen
            print(f"  {url}: {e}", file=sys.stderr)
    sys.exit("Kein Overpass-Server erreichbar – später nochmal versuchen.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lat", type=float, default=50.5558, help="Mittelpunkt (Standard: Fulda)")
    ap.add_argument("--lon", type=float, default=9.6808)
    ap.add_argument("--km", type=float, default=100)
    ap.add_argument("--out", default=os.path.join(HIER, "daten", "laeden.csv"))
    a = ap.parse_args()

    print(f"Suche Läden im Umkreis von {a.km:g} km …")
    roh = laden(a.lat, a.lon, a.km)
    zeilen, gesehen = [], set()
    for e in roh:
        t = e.get("tags", {})
        name = t.get("name")
        if not name:
            continue
        if any(k in t for k in ("website", "contact:website", "url")):
            continue
        c = e.get("center", e)
        ort = t.get("addr:city") or t.get("addr:place") or ""
        s = slug(f"{name} {ort}") or slug(name)
        if s in gesehen:
            s = f"{s}-{e['id']}"
        gesehen.add(s)
        strasse = " ".join(x for x in (t.get("addr:street"), t.get("addr:housenumber")) if x)
        social = t.get("contact:facebook") or t.get("contact:instagram") or t.get("facebook") or t.get("instagram") or ""
        zeilen.append({
            "km": round(km(a.lat, a.lon, c["lat"], c["lon"]), 1),
            "name": name,
            "strasse": strasse,
            "plz": t.get("addr:postcode", ""),
            "ort": ort,
            "telefon": t.get("phone") or t.get("contact:phone") or "",
            "oeffnungszeiten": t.get("opening_hours", ""),
            "kueche": t.get("cuisine", ""),
            "social_media": social,
            "lat": c["lat"],
            "lon": c["lon"],
            "slug": s,
            "google_check": "https://www.google.com/search?q=" + urllib.parse.quote(f"{name} {ort or strasse} website"),
            "osm": f"https://www.openstreetmap.org/{e['type']}/{e['id']}",
            "status": "",
            "notiz": "",
        })
    zeilen.sort(key=lambda z: z["km"])
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(zeilen[0].keys()), delimiter=";")
        w.writeheader()
        w.writerows(zeilen)
    print(f"{len(roh)} Läden gefunden, davon {len(zeilen)} ohne eingetragene Website → {a.out}")


if __name__ == "__main__":
    main()
