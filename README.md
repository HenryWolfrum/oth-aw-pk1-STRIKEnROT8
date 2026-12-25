================================================================================
STRIKE+ROT8 - Terminal Typing-Rotation Game
================================================================================

VERWENDETE PYTHON-VERSION:
--------------------------
Getestet mit: Python 3.14.0

Betriebssystem: Windows 11


BENUTZUNG DES PROGRAMMS:
------------------------

1. VORAUSSETZUNGEN:
   - Windows Betriebssystem (verwendet msvcrt)
   - Alle 10 .py Dateien im selben Verzeichnis

2. PROGRAMMSTART:

   Öffne die Eingabeaufforderung (CMD) im Projektverzeichnis und führe aus:

   > python spiel.py

   ODER (falls Python nicht im PATH):

   > py spiel.py

   ODER (direkt, falls .py-Dateien mit Python verknüpft sind):

   > spiel.py


3. STEUERUNG:
   - Im Menü: Pfeiltasten HOCH/RUNTER für Navigation
              Beliebige Taste zum "Schießen" und Aktivieren

   - Im Spiel: Buchstaben/Zahlen schießen
               Pfeiltasten LINKS/RECHTS zum Rotieren
               Pfeiltasten HOCH/RUNTER für Cursor-Position

4. SPIELZIEL:
   Zerstöre alle Blöcke bevor die Zeit abläuft!
   Tippe das angezeigte Zeichen und schieße es auf den Block.


DEBUGGING - FALLS DAS PROGRAMM NICHT STARTET:
----------------------------------------------

FEHLER: "Python wird nicht als interner oder externer Befehl erkannt"
LÖSUNG:
  - Versuche stattdessen: py spiel.py
  - Falls das auch nicht geht: Python ist nicht installiert oder nicht im PATH
  - Python-Installation prüfen: python --version

FEHLER: "ModuleNotFoundError" oder Import-Fehler
LÖSUNG:
  - Überprüfe mit: dir *.py (sollte 10 Dateien anzeigen)
  - Erforderliche Dateien siehe "DATEIÜBERSICHT" unten

FEHLER: Grafikfehler, überlappende Zeichen, unlesbarer Text
LÖSUNG:
  - Empfehlung: Terminal maximieren


FEHLER: Programm ruckelt, friert ein oder Timer läuft nicht
LÖSUNG:
  - Strg+C drücken zum Beenden und neu starten
  - CPU-Auslastung im Task Manager prüfen
  - Bei extremen Performance-Problemen: config.json anpassen (round_time_bonus erhöhen)


AUTOMATISCH GENERIERTE DATEIEN:
--------------------------------
Beim ersten Start werden automatisch erstellt:
- config.json       (Spiel-Konfiguration)
- highscores.json   (nach erstem Highscore)

Diese können bei Problemen gelöscht werden - sie werden neu generiert.


SPIELREGELN (KURZFASSUNG):
---------------------------
- Schieße Zeichen auf passende Blöcke
- Rotiere das Spielfeld mit Pfeiltasten
- Weiße Blöcke: Normal zerstörbar
- Lila Blöcke: Unzerstörbar (Hindernisse)
- Grüne Blöcke: Verkettet, beide nacheinander treffen
- Gelbe Blöcke: Nur in bestimmter Rotation zerstörbar
- Baue Combos auf (innerhalb 2 Sekunden) für Multiplikator

KOMPLEXITÄTSSTUFEN:
---------------------------
- Stufe 0: Zahlen
- Stufe 1: Zahlen + Buchstaben
- Stufe 2: Zahlen + Buchstaben + Infinityblöcke
- Stufe 3: Stufe 1 auf 4x4
- Stufe 4: Stufe 2 auf 4x4
- Stufe 5: Stufe 4 + verkette Blöcke
- Stufe 6: Stufe 5 + Rotationsblock
- Stufe 7: Stufe 5 + 2xRotationsblock


KONFIGURATION (OPTIONAL):
--------------------------
Bearbeite config.json um Einstellungen anzupassen:

{
  "start_round": 1,          // Startrunde
  "round_time_bonus": 15     // Bonus-Sekunden pro Runde
}


DATEIÜBERSICHT:
---------------
spiel.py              - Haupteinstiegspunkt
game_manager.py       - Spiellogik und Level-Generierung
renderer.py           - Grafik/Darstellung
collision_handler.py  - Kollisionserkennung
input_handler.py      - Tastatur-Steuerung
timer.py              - Zeit-Management
menu_navigator.py     - Menü-System
highscore_manager.py  - Highscore-Verwaltung
config_manager.py     - Konfigurations-Verwaltung
structure.py          - Datenstruktur


VERWENDUNG VON KI:
------------------

KI-TOOLS:
- ChatGPT (GPT-4): Code-Generierung, Debugging, Algorithmen
- Claude (Sonnet): Code-Review, Optimierungen, Refactoring

KOMPLETT KI-GENERIERT:
- config_manager.py       → Claude
- highscore_manager.py    → Claude
- timer.py (größtenteils) → Claude

TEILWEISE KI-UNTERSTÜTZT:
- renderer.py      → Threading-Locks, COORD-Struktur, ASCII-Logo
- game_manager.py  → Matrix-Rotation Algorithmus
- input_handler.py → msvcrt Input-Loop
- Weitere Dateien  → einzelne Funktionen, Code-Zeilen

Alle verwendeten Code-Segmente sind in den jeweiligen Dateien mit
"REFERENZ: [URL]" markiert.

SYSTEMANFORDERUNGEN:
--------------------
- Betriebssystem: Windows 10/11
- Python: 3.7 oder höher (getestet mit 3.14.0)
- Bibliotheken: Python Standard Library


CREDITS:
--------
Entwicklung:     Henry Wolfrum
Kurs:            Programmieren 1 (Python)
Dozent:          Prof. Dr.-Ing. Thomas Nierhoff
Semester:        Wintersemester 2024/25
Institution:     OTH Amberg-Weiden


================================================================================
Entwickelt als benotete Aufgabe für "Programmieren 1 (Python)"
Henry Wolfrum - Wintersemester 2024/25
================================================================================
