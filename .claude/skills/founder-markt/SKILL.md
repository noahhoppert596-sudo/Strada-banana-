---
name: founder-markt
description: Marktanalyse für eine Geschäftsidee - Zielgruppe, Marktgröße am Standort, Wettbewerber, Laufkundschaft, Preisniveau. Nutzen, wenn jemand wissen will, ob es für eine Idee genug Nachfrage an einem Ort gibt oder wer die Konkurrenz ist.
---

# Founder Markt – Gibt es den Markt?

Lies `business.md`. Falls nicht vorhanden: erst die Eckdaten erfragen (oder `founder-start` nutzen).

## Vorgehen

1. **Zielgruppen-Segmente** – 3 bis 5 konkrete Segmente (z. B. „Pendler 6–9 Uhr“, „Studierende“, „Familien am Wochenende“). Pro Segment: Größe am Standort (Schätzung mit Rechenweg), Kaufanlass, Zahlungsbereitschaft.
2. **Marktgröße von unten gerechnet** (Bottom-up, nicht „1 % von Deutschland“):
   `Menschen im Einzugsgebiet × Anteil Zielgruppe × Kaufhäufigkeit × Bon = Umsatzpotenzial/Monat`
3. **Wettbewerb** – Wenn Websuche verfügbar ist: echte Anbieter im Umkreis suchen (Name, Entfernung, Preis, Bewertung). Sonst typische Wettbewerbertypen benennen und markieren, dass es Annahmen sind.
4. **Lücke** – Was machen alle gleich? Wo ist die Lücke (Öffnungszeit, Preis, Qualität, Tempo, Spezialisierung)?
5. **Laufkundschaft / Sichtbarkeit** – Bei Ladengeschäften: Passanten pro Stunde schätzen (Bahnhof ~1.000–3.000/h zur Rushhour, Nebenstraße ~50–200/h). Bei Online: Suchvolumen-Schätzung.

## Ausgabe

Hänge an `business.md` an:

```markdown
## Markt
| Segment | Größe | Bon | Frequenz | Potenzial/Monat |
...
Wettbewerb: ...
Lücke: ...
Passanten/h (Spitze/Durchschnitt): ...
Fazit Markt: 🟢/🟡/🔴 + 1 Satz
```

Diese Zahlen (Passanten, Kaufquote, Bon) nutzt `founder-szenario` später als Eingabe.
