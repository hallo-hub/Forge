# Schnittstellen (vorläufig)
- ForgeModule: `id`, `title`, `create_widget(context) -> QWidget`
- Context: `config` (get/set/save), `logger`
- Anmeldung: `ModuleRegistry.register()` in forge/__main__.py; IDs sind eindeutig.
