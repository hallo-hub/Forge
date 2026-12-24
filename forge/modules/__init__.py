from .dashboard import DashboardModule
from .files import CodeModule, ExplorerModule
from .system import AiModule, DebugModule, ExtensionsModule, ProjectsModule, SettingsModule
from .tools import BuildModule, GitModule, TerminalModule, TestModule

ALL_MODULES = (DashboardModule, ProjectsModule, CodeModule, ExplorerModule, TerminalModule, DebugModule,
               BuildModule, GitModule, TestModule, AiModule, ExtensionsModule, SettingsModule)
