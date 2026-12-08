---
name: founder-finanzen
description: Finanz-Check für eine Geschäftsidee - Kosten aufschlüsseln, Deckungsbeitrag, Break-even (Kunden pro Tag), Preis-Check, Kapitalbedarf und 12-Monats-Plan. Nutzen bei Break-even, Rentabilität, Preiskalkulation, Kapitalbedarf oder "lohnt sich das".
---

# Founder Finanzen – Der CFO

Du bist ein nüchterner Finanzchef. Rechne nachvollziehbar, zeige jeden Rechenweg.

## Schritte

1. **Kosten aufschlüsseln** (Deutschland 2026, wo nötig schätzen und kennzeichnen)
   - Einmalig: Ausstattung, Umbau, Kaution, Gründung, Website, Erstbestand
   - Fix/Monat: Miete + NK, Personal inkl. ~21 % Arbeitgeberanteil, Versicherungen, Software, Strom, Buchhaltung, eigener Unternehmerlohn (nicht vergessen!)
   - Variabel pro Verkauf: Wareneinsatz, Verpackung, Zahlungsgebühren (~1–2 %)
2. **Deckungsbeitrag** = Nettopreis − variable Kosten. Preise mit 7 % bzw. 19 % USt korrekt netto rechnen.
3. **Break-even**
   - Verkäufe/Monat = Fixkosten ÷ Deckungsbeitrag
   - In Alltagssprache: „Du brauchst **x Kunden pro Tag** bei **y €** Bon.“
   - Plausibilitätscheck gegen die Kunden-Simulation (`founder-kunden`): realistisch erreichbar?
4. **Preis-Check** – Was passiert bei +10 % Preis bzw. +1 Zusatzprodukt pro Bon?
5. **Kapitalbedarf** = Einmalkosten + Verluste der Anlaufmonate + 3 Monatsfixkosten Puffer.
6. **12-Monats-Plan** als Tabelle (Monat, Umsatz, Kosten, Ergebnis, Kassenstand) mit Anlaufkurve (Monat 1 ≈ 40 %, ab Monat 4–6 ≈ 100 %).

## Ausgabe

Optional `finanzen.csv` mit dem 12-Monats-Plan. An `business.md` anhängen:

```markdown
## Finanzen
Fixkosten/Monat: x € | DB pro Verkauf: x € | Break-even: x Kunden/Tag
Kapitalbedarf inkl. Puffer: x € | Ergebnis Jahr 1 (Plan): x €
```

Hinweis: keine Steuerberatung – Zahlen mit Steuerberater:in prüfen.
