# Das Schwarze Auge: Die Nordlandtrilogie – Gemeinsamer Starter & Gesamtpaket

Alles an einem Ort für alle drei klassischen Teile der Nordlandtrilogie (*Realms of Arkania*):

1. **Die Schicksalsklinge** (*Blade of Destiny*, 1992) — Repository: https://github.com/MeowMuhMuhCow/schicksalsklinge
2. **Sternenschweif** (*Star Trail*, 1994) — Repository: https://github.com/MeowMuhMuhCow/sternenschweif
3. **Schatten über Riva** (*Shadows over Riva*, 1996) — Repository: https://github.com/MeowMuhMuhCow/riva

> **Hinweis:** Es werden **keine** urheberrechtlich geschützten Original-Spieldaten mitgeliefert. Zum Spielen wird die **deutsche GOG-Fassung** benötigt. Bei der nativen Schicksalsklinge passen auch deutsche CD-Daten V3.02de mit identischer SCHICKM.EXE.

Was sich wann geändert hat: [AENDERUNGEN.md](AENDERUNGEN.md)

---

## Drei Wege zum Spielen im gemeinsamen Starter (`NORDLANDTRILOGIE.EXE`)

- **Spielen (Windows):** Startet den nativen 32-Bit-Windows-Port direkt ohne DOSBox im originalgetreuen 4:3-Bild (Vollbild oder 2x–5x-Fenster, CD-Musik, Original-Vorspann, optionales Live-Probenlog, bei der Schicksalsklinge flüssiges Drehen und kein Mauszeiger-Flackern).
- **DOS-Fassung patchen / In DOSBox spielen:** Erzeugt aus der deutschen GOG-Fassung fehlerbereinigte DOS-Programme (`Wichtige Fixes` und `Alle Fixes`), ohne Originaldateien zu überschreiben, und startet diese auf Wunsch direkt in der GOG-DOSBox.
- **Im Browser spielen:** Öffnet die Online-Fassung im Standardbrowser (*Die Schicksalsklinge*: https://meowmuhmuhcow.github.io/schicksalsklinge/ — *Sternenschweif*: https://meowmuhmuhcow.github.io/sternenschweif/ — *Schatten über Riva*: https://meowmuhmuhcow.github.io/riva/).

---

## Download

Das spielfertige Gesamtpaket **`Nordlandtrilogie_1.0_Test.zip`** (inkl. `NORDLANDTRILOGIE.EXE` sowie `Nativ/`, `DOS/` und `Browser/` für alle drei Teile) steht unter **[Releases](https://github.com/MeowMuhMuhCow/nordlandtrilogie/releases)** bereit.

---

## Starter selber bauen (Windows)

Wer nur spielen will, braucht das nicht und nimmt das fertige Paket unter [Releases](https://github.com/MeowMuhMuhCow/nordlandtrilogie/releases).

**Das brauchst du:**
- den Quelltext: oben auf dieser Seite **Code → Download ZIP** und entpacken
- einen kostenlosen C++-Compiler, der 32-Bit-Programme bauen kann, z. B. [w64devkit](https://github.com/skeeto/w64devkit/releases): die Datei `w64devkit-x86-….exe` herunterladen, starten und nach `Starter\Compiler` entpacken. Dev-C++ (TDM-GCC) und MSYS2 (mingw32) gehen auch.

Python und SDL2 musst du nicht installieren.

**So geht's:** Im Ordner `Starter` die Datei **`SELBER_BAUEN.bat`** doppelklicken. Danach liegt der Starter unter `Starter\build\NORDLANDTRILOGIE.EXE`. Von dort lässt er sich direkt starten. Wer ihn woanders hinkopiert, legt `spiele.json`, `extras.json`, die `fanpatch_*.json` und den Ordner `mods` aus `Starter` daneben. Fehlt der Compiler, sagt das Skript, was zu tun ist. Liegt er in einem anderen Ordner, hilft `SELBER_BAUEN.bat -Compiler "D:\Ordner\bin"`.

Die drei Spiele werden dabei nicht mitgebaut, ihr Quelltext liegt in den oben verlinkten Repositories.

---

## Inhalt dieses Repositories

- [`LIESMICH.md`](LIESMICH.md) — Kurzanleitung für Spieler (Deutsch)
- [`LIZENZEN.md`](LIZENZEN.md) — Lizenzübersicht (GPL v3 / MIT / LGPL v2.1)
- [`Starter/`](Starter/) — C/C++-Quelltext des gemeinsamen Starters (`NORDLANDTRILOGIE.EXE`) inkl. `spiele.json`, `extras.json` und Bauskripten (`SELBER_BAUEN.bat` mit `selber_bauen.ps1`, `bauen_starter.py`)
