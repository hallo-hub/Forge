# Launcher und Executable (Endphase, noch nicht umgesetzt)
1. FORGE mit PyInstaller als Ordner-Build zur Executable bauen.
2. Als GitHub Release mit Versionsnummer und SHA-256-Liste veröffentlichen.
3. Liste digital signieren (Ed25519); privater Schlüssel nie ins Repo.
4. Launcher: neueste Version laden, Signatur und Hashes prüfen, installieren, starten.
5. Bei Abweichung: nicht starten, neu herunterladen anbieten.
Requirements stecken in der Executable, Nutzer brauchen kein Python zum Starten.

Grenzen: Erkennt veränderte Dateien. Verhindert weder Kopieren noch Weitergabe,
und ein veränderter Launcher kann die Prüfung entfernen.

## Button "Bug melden"
Formular im Launcher:
- Titel (Pflicht)
- Beschreibung (Pflicht)
- Schritte zum Nachstellen (Pflicht)
- Erwartetes und tatsächliches Verhalten
- Betroffener Bereich (Launcher oder Modul), Schweregrad
- Automatisch ausgefüllt: FORGE-Version, Windows-Version
- Optional: Log-Auszug (vorher anzeigen und bearbeiten lassen)

Versand: öffnet im Browser ein vorausgefülltes GitHub-Issue, der Nutzer sendet selbst ab.
Kein Token im Launcher. Issues sind öffentlich, darauf im Formular hinweisen.
Screenshots zieht man direkt ins Issue.

## Download und Oberfläche
- Im Download liegt ganz oben gut sichtbar eine Datei namens "Launcher" (Launcher.exe) mit FORGE-Logo.
- Der Launcher ist die einzige Anlaufstelle: Installieren, Starten, Aktualisieren,
  Testen, Reparieren, Integritätsprüfung, Bug melden, Version und Lizenz anzeigen.
- Alle übrigen Dateien liegen in Unterordnern.
- Logo wird noch erstellt (PNG und ICO).
