"""Schnittstelle und Registry für alle FORGE-Module."""
import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from .config import Config
from .workspace import Workspace


@dataclass(frozen=True)
class Context:
    """Gemeinsame Systemdienste, die jedes Modul erhält."""
    config: Config
    logger: logging.Logger
    workspace: Workspace = field(default_factory=Workspace)


class ForgeModule(ABC):
    id: str
    title: str

    @abstractmethod
    def create_widget(self, context: Context):
        """Liefert das QWidget des Moduls."""


class ModuleRegistry:
    def __init__(self):
        self._modules = {}

    def register(self, module: ForgeModule):
        if module.id in self._modules:
            raise ValueError(f"Modul-ID doppelt: {module.id}")
        self._modules[module.id] = module

    def all(self):
        return list(self._modules.values())
