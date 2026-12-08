---
name: founder-kunden
description: Simuliert Käufer-Agenten - erzeugt 20 bis 50 realistische Personas aus der Zielgruppe, lässt jede einzeln entscheiden ob sie kauft, was, wie oft und warum nicht. Nutzen für Kundensimulation, Zielgruppentest, "würden Leute das kaufen", Preistest oder synthetisches Kundenfeedback.
---

# Founder Kunden – Käufer-Agenten

Lies `business.md` (Angebot, Preise, Standort, Markt-Segmente).

## Ablauf

1. **Personas erzeugen** – Standard 30 (auf Wunsch bis 100). Verteile sie nach den Segmenten aus „Markt“. Jede Persona bekommt:
   `#001 Lena, 27, Pendlerin, 2.400 € netto, kommt 7:10 am Laden vorbei, hat 4 Min. Zeit`
   Mische bewusst: Skeptiker, Sparfüchse, Stammkunden-Typen, Leute, die gar nicht Zielgruppe sind.
2. **Jede Persona entscheidet einzeln**, aus ihrer Sicht, in 1–2 Sätzen in der Ich-Form:
   - Bleibt stehen? Geht rein? Kauft? Was genau, zu welchem Preis?
   - Wie oft pro Monat käme sie wieder?
   - Wenn nein: der echte Grund (zu teuer, keine Zeit, kennt es nicht, Konkurrenz ist näher …)
   Sei streng: Menschen sind träge. Eine typische Kaufquote bei Passanten liegt bei 1–8 %, nicht 50 %.
3. **Auswertung**
   - Kaufquote (Käufer / Personas), Ø Bon, Ø Besuche/Monat
   - Top 3 Kaufgründe, Top 3 Ablehnungsgründe
   - Preis-Test: Bei welchem Preis kippen die meisten? (eine Zeile pro Preisstufe −20 %, aktuell, +20 %)
4. **Ein Satz Empfehlung**: Was würde die Kaufquote am stärksten erhöhen?

## Ausgabe

Tabelle im Chat (Nr, Name, Segment, Kauft?, Bon, Besuche/Monat, Grund) und an `business.md` anhängen:

```markdown
## Kunden-Simulation (n=30)
Kaufquote: x % | Ø Bon: x € | Ø Besuche/Monat: x
Gründe pro: ... | Gründe contra: ...
```

Hinweis an die Person: Das ist eine Simulation, kein Ersatz für 10 echte Gespräche mit echten Kunden – schlage am Ende 5 Fragen für solche Gespräche vor.
