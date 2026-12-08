---
name: founder-szenario
description: Rechnet 100 (oder mehr) Zufalls-Szenarien für die ersten 12 Monate eines Business durch (Monte-Carlo) und zählt, wie viele profitabel sind. Nutzen für "wie wahrscheinlich ist es, dass es klappt", Risikoanalyse, Best/Worst Case oder Szenario-Simulation.
---

# Founder Szenario – 100 Zukünfte durchspielen

Lies `business.md`. Nutze die Zahlen aus „Markt“, „Kunden“ und „Finanzen“.

## 1. Eingabe-Datei schreiben

Lege `szenario.json` an. Jede unsichere Zahl als Spanne `[min, max]`:

```json
{
  "name": "Bäckerei am Bahnhof",
  "tage_pro_monat": 26,
  "monate": 12,
  "passanten_pro_tag": [1500, 3000],
  "kaufquote": [0.02, 0.06],
  "bon": [3.5, 6.0],
  "wareneinsatz_quote": [0.28, 0.38],
  "fixkosten_monat": [7500, 9000],
  "anlaufkurve_monate": 4,
  "stammkunden_wachstum_monat": [0.00, 0.06],
  "startkapital": 40000,
  "anfangsinvestition": 25000
}
```

Für Online-/Dienstleistungs-Businesses: `passanten_pro_tag` = Besucher/Anfragen pro Tag, `bon` = Auftragswert.

## 2. Simulation starten

```bash
python3 <pfad-zu-diesem-skill>/scripts/simulation.py szenario.json --runs 100
```

Das Skript braucht nur Python 3 (keine Pakete). Es gibt aus: Anzahl profitabler Szenarien, Median-Gewinn, schlechtestes/bestes Szenario, Monat des Break-even, Anteil der Szenarien, in denen das Geld ausgeht. Mit `--json` maschinenlesbar.

## 3. Erklären

- „In **X von 100** Szenarien bist du nach 12 Monaten im Plus.“
- Was unterscheidet die guten von den schlechten Szenarien? (Das Skript gibt die Empfindlichkeit pro Eingabe aus – nenne die wichtigste Stellschraube.)
- Wenn das Geld in >10 % der Szenarien ausgeht: deutlich warnen.

An `business.md` anhängen:

```markdown
## Szenarien (100 Läufe)
Profitabel: X/100 | Median Ergebnis 12 M: x € | Break-even: Monat x | Pleite-Risiko: x %
Wichtigste Stellschraube: ...
```
