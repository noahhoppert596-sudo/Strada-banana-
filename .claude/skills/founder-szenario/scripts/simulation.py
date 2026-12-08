#!/usr/bin/env python3
"""Monte-Carlo-Simulation für die ersten Monate eines Business.

Aufruf:  python3 simulation.py szenario.json [--runs 100] [--seed 1] [--json]
Nur Standardbibliothek. Alle Spannen [min, max] werden gleichverteilt gezogen.
"""
import argparse
import json
import random
import statistics
import sys

DEFAULTS = {
    "tage_pro_monat": 26,
    "monate": 12,
    "anlaufkurve_monate": 3,
    "stammkunden_wachstum_monat": [0.0, 0.03],
    "wareneinsatz_quote": [0.3, 0.3],
    "startkapital": 0,
    "anfangsinvestition": 0,
}
SPANNEN = ["passanten_pro_tag", "kaufquote", "bon", "wareneinsatz_quote",
           "fixkosten_monat", "stammkunden_wachstum_monat"]


def ziehe(wert, rnd):
    if isinstance(wert, (list, tuple)):
        lo, hi = float(wert[0]), float(wert[1])
        return rnd.uniform(min(lo, hi), max(lo, hi))
    return float(wert)


def ein_lauf(cfg, rnd):
    p = {k: ziehe(cfg[k], rnd) for k in SPANNEN}
    kasse = cfg["startkapital"] - cfg["anfangsinvestition"]
    kumuliert = -cfg["anfangsinvestition"]
    break_even = None
    pleite = False
    tiefster_stand = kasse
    for m in range(1, int(cfg["monate"]) + 1):
        anlauf = min(1.0, 0.35 + 0.65 * m / max(1, cfg["anlaufkurve_monate"]))
        wachstum = (1 + p["stammkunden_wachstum_monat"]) ** (m - 1)
        tage_umsatz = []
        for _ in range(int(cfg["tage_pro_monat"])):
            schwankung = rnd.gauss(1.0, 0.18)
            kunden = max(0.0, p["passanten_pro_tag"] * p["kaufquote"] * anlauf * wachstum * schwankung)
            tage_umsatz.append(kunden * p["bon"] * rnd.uniform(0.9, 1.1))
        umsatz = sum(tage_umsatz)
        gewinn = umsatz * (1 - p["wareneinsatz_quote"]) - p["fixkosten_monat"]
        kasse += gewinn
        kumuliert += gewinn
        tiefster_stand = min(tiefster_stand, kasse)
        if break_even is None and kumuliert >= 0:
            break_even = m
        if kasse < 0 and cfg["startkapital"] > 0:
            pleite = True
    return {"ergebnis": kumuliert, "break_even": break_even, "pleite": pleite,
            "tiefster_kassenstand": tiefster_stand, "parameter": p}


def empfindlichkeit(laeufe):
    """Korrelation jeder Eingabe mit dem Ergebnis (welche Stellschraube zählt am meisten)."""
    ergebnisse = [l["ergebnis"] for l in laeufe]
    out = {}
    for k in SPANNEN:
        werte = [l["parameter"][k] for l in laeufe]
        if statistics.pstdev(werte) == 0 or statistics.pstdev(ergebnisse) == 0:
            continue
        out[k] = round(statistics.correlation(werte, ergebnisse), 2)
    return dict(sorted(out.items(), key=lambda kv: -abs(kv[1])))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("datei")
    ap.add_argument("--runs", type=int, default=100)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with open(a.datei, encoding="utf-8") as f:
        cfg = {**DEFAULTS, **json.load(f)}
    fehlend = [k for k in ("passanten_pro_tag", "kaufquote", "bon", "fixkosten_monat") if k not in cfg]
    if fehlend:
        sys.exit("Fehlende Felder in der JSON-Datei: " + ", ".join(fehlend))
    rnd = random.Random(a.seed)
    laeufe = [ein_lauf(cfg, rnd) for _ in range(a.runs)]
    erg = sorted(l["ergebnis"] for l in laeufe)
    be = [l["break_even"] for l in laeufe if l["break_even"]]
    res = {
        "name": cfg.get("name", "Business"),
        "laeufe": a.runs,
        "profitabel": sum(1 for e in erg if e > 0),
        "median_ergebnis": round(statistics.median(erg)),
        "schlechtestes": round(erg[0]),
        "bestes": round(erg[-1]),
        "p10": round(erg[int(0.1 * (a.runs - 1))]),
        "p90": round(erg[int(0.9 * (a.runs - 1))]),
        "break_even_median_monat": statistics.median(be) if be else None,
        "pleite_quote": round(sum(l["pleite"] for l in laeufe) / a.runs, 3),
        "empfindlichkeit": empfindlichkeit(laeufe),
    }
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return
    eur = lambda x: f"{x:,.0f} €".replace(",", ".")
    print(f"\n  {res['name']} – {a.runs} Szenarien über {cfg['monate']} Monate\n")
    print(f"  Profitabel:        {res['profitabel']}/{a.runs}")
    print(f"  Median-Ergebnis:   {eur(res['median_ergebnis'])}")
    print(f"  10 % / 90 %:       {eur(res['p10'])} / {eur(res['p90'])}")
    print(f"  Schlechtestes:     {eur(res['schlechtestes'])}")
    print(f"  Bestes:            {eur(res['bestes'])}")
    print(f"  Break-even:        " + (f"Monat {res['break_even_median_monat']:g} (Median)" if be else "nicht erreicht"))
    print(f"  Geld geht aus in:  {res['pleite_quote'] * 100:.0f} % der Szenarien")
    print("  Stellschrauben (Korrelation mit Ergebnis):")
    for k, v in res["empfindlichkeit"].items():
        print(f"    {k:<28} {v:+.2f}")
    ampel = "PROFITABEL" if res["profitabel"] >= 0.6 * a.runs else ("ANPASSEN" if res["profitabel"] >= 0.35 * a.runs else "NICHT GRÜNDEN (so)")
    print(f"\n  Ergebnis: {ampel}\n")


if __name__ == "__main__":
    main()
