# Döner-Akquise – so gehst du vor

## Vorbereitung (einmalig, ca. 1 Stunde)
1. In `doener/tools/seiten_bauen.py` oben bei **EDIT** deine Handynummer und Preise eintragen.
2. `python3 doener/tools/seiten_bauen.py --max-km 25` neu ausführen → Flyer in `doener/tools/ausgabe/flyer.html`.
3. Branch in `main` übernehmen, damit die Vorschauseiten unter
   `https://noahhoppert596-sudo.github.io/Strada-banana-/doener/l/<name>/` live sind. **QR-Codes einmal mit dem Handy testen.**
4. Flyer im Browser öffnen → Drucken → A4, ohne Ränder. 4 Flyer pro Seite, schneiden.
5. Vor jedem Besuch: Google-Link aus `laeden.csv` (Spalte `google_check`) öffnen – hat der Laden doch schon eine Website oder hat er zu? Dann überspringen.

## Route Tag 1 (Fulda Innenstadt, alles zu Fuß)
Bahnhofsgrill (Kurfürstenstr. 38) → Duy Duy (Magdeburger Str. 21) → Troja (Rabanusstr. 1) → Mira Döner (Leipziger Str. 30) →
Döner Pizzahaus (Mittelstr. 36) → Crunchy Kebap (Robert-Kircher-Str. 6) → Adana (Löherstr. 30) → Captain Kebap (Leipziger Str. 117)

**Beste Zeit:** 14:30–17:00 Uhr (nach dem Mittagsgeschäft, vor dem Abend). Nie zur Mittagszeit.

## Gespräch (60 Sekunden)
> „Hallo, ich bin Noah, ich mache Websites für Betriebe hier in Fulda. Mir ist aufgefallen, dass ihr bei Google keine eigene Seite habt –
> ich hab euch deshalb schon mal eine gebaut. Darf ich sie kurz zeigen? Dauert eine Minute.“

Handy zeigen: **Seite öffnen → „Jetzt geöffnet“ oben zeigen → Speisekarte → Anruf-Knopf.**

> „Speisekarte und Fotos mache ich natürlich mit euren echten Preisen und Bildern. Kostet einmalig X €, danach X € im Monat –
> da ist alles drin: Hosting, Änderungen an der Karte, wenn die Preise steigen. Ihr müsst euch um nichts kümmern.“

Dann Flyer da lassen: „Schaut es euch in Ruhe an, meine Nummer steht drauf.“

## Typische Einwände
| Einwand | Antwort |
|---|---|
| „Wir haben Google/Instagram.“ | „Super – die Website kommt da direkt rein. Viele schauen erst die Speisekarte an, bevor sie kommen. Bei Google steht oft eine alte Karte.“ |
| „Zu teuer.“ | „Das sind ca. 2 Döner pro Monat. Wenn dadurch eine Familie pro Woche mehr kommt, hat sich das erledigt.“ |
| „Brauchen wir nicht, wir sind voll.“ | „Dann passt's gerade – kein Problem. Ich lass euch den Flyer da, falls es mal ruhiger wird.“ |
| „Der Chef ist nicht da.“ | Flyer da lassen, Namen vom Chef und beste Zeit fragen, in der Liste notieren, in 2–3 Tagen wieder hin. |

**Wichtig:** Keine E-Mails oder WhatsApps ohne Erlaubnis schicken (Werbe-E-Mails ohne Einwilligung sind abmahnbar).
Persönlich vorbeigehen und Flyer/Brief einwerfen ist erlaubt. Anrufen nur, wenn sie dir die Nummer selbst geben oder zurückrufen wollen.

## Wenn jemand Ja sagt
1. Kurzen schriftlichen Auftrag (Leistung, Preis, Laufzeit, Kündigung) – per WhatsApp-Foto unterschreiben lassen reicht fürs Erste.
2. Fotos vom Laden und Essen selbst machen (Handy reicht, Tageslicht), echte Speisekarte abfotografieren.
3. Angaben fürs **Impressum** holen: voller Name des Inhabers, Anschrift, ggf. USt-ID. Datenschutzerklärung mit einem Generator erstellen.
4. Domain kaufen (z. B. `name-doener.de`, ca. 10–15 €/Jahr), Seite bei einem Hoster wie Netlify oder Cloudflare Pages (kostenlos) aufsetzen.
   Die Entwurfs-Version des Ladens wird dafür mit `entwurf=False` gebaut (wie die Demo).
5. Google-Unternehmensprofil des Ladens: Website-Link eintragen (zeigt der Inhaber dir am Handy).

## Rechtliches für dich
- **Gewerbe anmelden** (Gewerbeamt Fulda, ca. 20–40 €), **Kleinunternehmerregelung** prüfen (keine Umsatzsteuer auf Rechnungen bis 25.000 € Umsatz im Vorjahr).
- Rechnungen mit fortlaufender Nummer schreiben.

## Liste führen
In `doener/tools/daten/laeden.csv` die Spalten `status` (besucht / Interesse / Ja / Nein / nochmal) und `notiz` pflegen.
