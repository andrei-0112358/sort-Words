# Wörter sortieren und Duplikate entfernen (Python)

## Beschreibung
Dieses Projekt ist ein kleines Python-Skript, das eine Textdatei mit Wörtern oder Phrasen verarbeitet. Ziel ist es, **Duplikate zu entfernen**, die Einträge **alphabetisch zu sortieren** und das Ergebnis in eine neue Datei zu schreiben.
Es eignet sich besonders für Sprachlern- oder Datenaufbereitungsprojekte, bei denen Listen von Vokabeln oder Phrasen konsolidiert werden müssen.

## Funktionsweise
1. Das Skript liest die Datei `words.txt` zeilenweise ein.
2. **Whitespace** und Zeilenumbrüche werden entfernt.
3. Duplikate werden entfernt, indem die Liste in ein **Set** umgewandelt und anschließend wieder in eine Liste zurückkonvertiert wird.
4. Die Phrasen werden alphabetisch sortiert.
5. Die sortierte Liste wird in `phrases_sorted.txt` geschrieben.

## Ablauf
1. Datei `words.txt` mit den Phrasen vorbereiten (eine Phrase pro Zeile).
2. Skript ausführen:

   ```bash
   python sort_phrases.py
   ```
3. Ergebnis:

   * Duplikate entfernt
   * Alphabetisch sortiert
   * Neue Datei `phrases_sorted.txt` erstellt

## Anpassungen
* Dateinamen können nach Bedarf geändert werden.
* Sortierung kann bei Bedarf angepasst werden (z. B. nach Länge, nicht alphabetisch).
* Vorverarbeitung der Phrasen (z. B. Kleinbuchstaben-Konvertierung) kann leicht ergänzt werden.

## Ausführen
1. Stellen Sie sicher, dass `words.txt` im gleichen Verzeichnis liegt.
2. Starten Sie das Skript:

   ```bash
   python sort_phrases.py
   ```
3. Nach erfolgreichem Lauf erscheint die Datei `phrases_sorted.txt` mit den sortierten und bereinigten Phrasen.

## Voraussetzungen
* Python 3.x
* UTF-8 codierte Eingabedatei (`words.txt`)
* Schreibrechte im Arbeitsverzeichnis, um `phrases_sorted.txt` zu erstellen
