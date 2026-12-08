# Founder-Skills für Claude

11 Skills, die eine Geschäftsidee durchtesten – vom Steckbrief bis zur Ampel **PROFITABEL / ANPASSEN / NICHT GRÜNDEN**.
Dazu eine animierte Pixel-Simulation: `founder/index.html`.

| Skill | Rolle |
|---|---|
| founder-start | Coach, Steckbrief, Reihenfolge |
| founder-markt | Marktanalyse |
| founder-kunden | Käufer-Agenten (20–100 Personas) |
| founder-finanzen | Finanzchef, Break-even |
| founder-szenario | 100 Monte-Carlo-Szenarien (Python-Skript) |
| founder-investor | Konträrer Investor (fiktiv) |
| founder-marketing | Marketingleiter, erste 100 Kunden |
| founder-vorstand | Vorstandssitzung mit Abstimmung |
| founder-launch | Launch-Kalender |
| founder-businessplan | One-Pager / ausführlich |
| founder-pitch | Pitch, Folien, Video-Skript |

## Installation (Claude Code)

```bash
# global für alle Projekte
mkdir -p ~/.claude/skills && cp -r founder/skills/* ~/.claude/skills/
# oder nur für ein Projekt
mkdir -p .claude/skills && cp -r founder/skills/* .claude/skills/
```

Für claude.ai: jeden Skill-Ordner einzeln als ZIP unter *Einstellungen → Fähigkeiten → Skill hochladen* hinzufügen (ZIPs liegen in `founder/zips/`).

## Benutzen

```
Starte founder-start: Ich will eine Bäckerei am Bahnhof Fulda eröffnen, Croissant 2,40 €.
```

Simulation einzeln testen:

```bash
python3 founder/skills/founder-szenario/scripts/simulation.py founder/beispiel-szenario.json --runs 100
```

Keine Rechts-, Steuer- oder Finanzberatung.

## Im Repo aktiv

Eine Kopie liegt in `.claude/skills/` – jede Claude-Code-Sitzung (lokal oder in der Cloud) in diesem Repo lädt die Skills automatisch.
Wenn du einen Skill in `founder/skills/` änderst, kopiere ihn danach neu: `cp -r founder/skills/* .claude/skills/`
