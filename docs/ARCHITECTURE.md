# Architektur (vorläufig, Prüfung durch ChatGPT offen)
- forge/core: Konfiguration, Logging, Modul-Schnittstelle (ohne Qt)
- forge/ui: Hauptfenster
- forge/modules: je Modul eine Datei bzw. ein Paket
Module importieren nur aus core, nicht voneinander.
