# TikTok Shop (Affiliate) – ehrliche Version

## Das Modell in einem Satz
Du machst kurze Videos zu Produkten aus dem TikTok Shop, verlinkst das Produkt und bekommst pro Verkauf Provision
(bei Kosmetik meist 10–20 % vom Preis). Gute Videos kann die Marke zusätzlich mit Werbebudget pushen (GMV Max).

## Was du realistisch erwarten kannst
- Produkt 25 €, 15 % Provision = **3,75 € pro Verkauf**. Für 500 € im Monat brauchst du ca. 130 Verkäufe.
- Die ersten 4–8 Wochen: Follower aufbauen, wenig bis kein Geld. Danach hängt es an 1–2 Videos, die laufen.
- Die „3.600 €/Tag“ aus dem Video sind **Umsatz der Marke**, nicht Gewinn des Creators.

## Voraussetzungen (vor dem Start in der App prüfen)
- **18+** und laut aktuellen Angaben **ca. 1.000 Follower** für das Affiliate-Programm in Deutschland
  (Angaben kommen aus Drittanbieter-Ratgebern – in der App unter *Profil → Creator-Tools → TikTok Shop* steht, was für dich gilt).
- **Gewerbe** (wie beim Website-Geschäft – ein Gewerbe für beides reicht, Tätigkeit „Online-Marketing / Webdesign“).
- Eigener, neuer Account für eine Nische (z. B. „Hautpflege-Produkte erklärt“) – **nicht** derselbe wie für die Döner-Websites.

## Die Regeln, damit der Account nicht gesperrt wird
1. **KI-Inhalte kennzeichnen.** Beim Posten den Schalter „KI-generierte Inhalte“ aktivieren. `schnitt.py` setzt zusätzlich das Etikett.
2. **Werbung kennzeichnen** („Werbung“ / „Anzeige“ – Pflicht in Deutschland bei Provision).
3. **Keine erfundenen Erfahrungen.** Eine KI-Person sagt *nicht* „das hat meine Haut verändert“, und es gibt keine
   ausgedachten Vorher-Nachher-Bilder. Das ist irreführende Werbung und genau der Grund für Sperren und Abmahnungen.
4. **Keine Heilversprechen** („heilt Akne“, „entfernt Falten“). Stattdessen: was drin ist, wie man es benutzt, was die Marke angibt.
5. Videos anderer Creator **nicht 1:1 kopieren** – das Format (Aufbau, Hook-Art) übernehmen ist ok, Text und Bild selbst machen.

## Der beste Trick, der erlaubt ist: echte Produktproben
Im Affiliate-Bereich kannst du bei vielen Produkten **kostenlose Proben** anfragen. Mit dem echten Produkt in der Hand
darfst du ehrlich zeigen, wie es aussieht, sich anfühlt und was dir auffällt – das konvertiert besser als jede KI-Person.
Google Flow nutzt du dann für **Zusatzbilder** (Produkt in schöner Szene, Zutaten, Animationen), nicht für Fake-Kunden.

## Produkt auswählen (wie im Video – das Prinzip stimmt)
- Löst ein klares Problem (z. B. trockene Haut, Augenringe kaschieren, Ordnung im Bad).
- Hat schon viele Verkäufe (im Affiliate-Marktplatz nach Verkäufen sortieren).
- Provision ≥ 12 %, Preis 15–40 €.
- Die Marke nutzt GMV Max / hat Werbebudget (steht oft in der Produktbeschreibung für Creator oder man fragt den Seller).

## Video-Formate, die ohne Täuschung funktionieren
Siehe `skripte.md` – 8 Formate mit Hook, Ablauf, Text und Google-Flow-Prompts.

## So machst du ein Video (ca. 30 Minuten)
1. Skript aus `skripte.md` nehmen, auf dein Produkt anpassen.
2. Clips machen: echte Handy-Aufnahmen vom Produkt **und/oder** Google-Flow-Clips aus den Prompts (9:16, je 3–5 s).
3. Clips in einen Ordner legen, `beispiel_plan.json` daneben kopieren und anpassen.
4. `python3 .claude/skills/video-schnitt/scripts/schnitt.py ordner/plan.json` → fertiges 1080×1920-Video mit Untertiteln, Kennzeichnung und Soundeffekten (Riser am Anfang, Whoosh bei Übergängen, Pop bei Text, Tippen bei Titeln, `"effekt": "boom"` für Überraschungen).
5. In TikTok hochladen, Produkt verlinken, trending Sound leise drunter, Schalter für KI-Inhalt + Werbung an.

## Skalieren (ehrlich)
Funktioniert ein Format, machst du dasselbe Format für ähnliche Produkte. Übersetzen in andere Sprachen klappt nur,
wenn du in dem Land auch Affiliate sein darfst – die „1 %-Methode“ aus dem Video (US-Shop über fremde Konten)
würde ich nicht machen: kein Vertrag, du bist komplett auf die Marke angewiesen.
