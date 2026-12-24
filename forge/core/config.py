"""Zentrale Konfiguration als JSON-Datei."""
import json
import os
from pathlib import Path

DEFAULTS = {"log_level": "INFO", "window_width": 1100, "window_height": 700,
            "extensions_enabled": False}


def default_dir() -> Path:
    base = os.environ.get("APPDATA")
    return Path(base) / "FORGE" if base else Path.home() / ".forge"


class Config:
    def __init__(self, path: Path):
        self.path = Path(path)
        self._data = dict(DEFAULTS)
        try:
            loaded = json.loads(self.path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                self._data.update(loaded)
        except FileNotFoundError:
            pass
        except ValueError:
            # Defekte Datei sichern, statt sie beim Speichern zu verlieren
            self.path.replace(self.path.with_suffix(".bak"))

    def get(self, key, default=None):
        return self._data.get(key, default)

    def set(self, key, value):
        self._data[key] = value

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self._data, indent=2), encoding="utf-8")
        tmp.replace(self.path)
