"""Lädt Erweiterungen: .py-Dateien mit register(registry). Führt fremden Code aus!"""
import importlib.util
from pathlib import Path


def load_extensions(directory: Path, registry, logger):
    loaded = []
    for file in sorted(Path(directory).glob("*.py")):
        try:
            spec = importlib.util.spec_from_file_location(f"forge_ext_{file.stem}", file)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            module.register(registry)
            loaded.append(file.name)
        except Exception:
            logger.exception("Erweiterung %s fehlgeschlagen", file.name)
    return loaded
