# Launcher und Executable (Endphase, noch nicht umgesetzt)
1. FORGE mit PyInstaller als Ordner-Build zur Executable bauen.
2. Als GitHub Release mit Versionsnummer und SHA-256-Liste veröffentlichen.
3. Liste digital signieren (Ed25519); privater Schlüssel nie ins Repo.
4. Launcher: neueste Version laden, Signatur und Hashes prüfen, installieren, starten.
5. Bei Abweichung: nicht starten, neu herunterladen anbieten.
Requirements stecken in der Executable, Nutzer brauchen kein Python zum Starten.

Grenzen: Erkennt veränderte Dateien. Verhindert weder Kopieren noch Weitergabe,
und ein veränderter Launcher kann die Prüfung entfernen.
