import pytest

from forge.core.config import Config
from forge.core.module import ForgeModule, ModuleRegistry


class Dummy(ForgeModule):
    id = title = "dummy"

    def create_widget(self, context):
        return None


def test_config_roundtrip(tmp_path):
    config = Config(tmp_path / "c.json")
    config.set("log_level", "DEBUG")
    config.save()
    assert Config(tmp_path / "c.json").get("log_level") == "DEBUG"


def test_broken_config_is_backed_up(tmp_path):
    (tmp_path / "c.json").write_text("{kaputt")
    assert Config(tmp_path / "c.json").get("log_level") == "INFO"
    assert (tmp_path / "c.bak").exists()


def test_duplicate_module_rejected():
    registry = ModuleRegistry()
    registry.register(Dummy())
    with pytest.raises(ValueError):
        registry.register(Dummy())
