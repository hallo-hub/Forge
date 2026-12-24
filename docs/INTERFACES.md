# Schnittstellen (vorläufig)
- ForgeModule: `id`, `title`, `create_widget(context) -> QWidget`
- Context: `config` (get/set/save), `logger`
- Anmeldung: `ModuleRegistry.register()` in forge/__main__.py; IDs sind eindeutig.
- Context.workspace: `root`, `set_root()`, `open_file()`, `on_root()`, `on_open_file()`
- Widgets dürfen `can_close() -> bool` anbieten.
- Erweiterung: .py-Datei mit `register(registry)`; standardmäßig deaktiviert.
