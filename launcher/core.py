"""Logik des Launchers (nur Standardbibliothek)."""
import hashlib
import io
import json
import os
import platform
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

REPO = "hallo-hub/Forge"
ROOT = Path(__file__).resolve().parent.parent


def venv_python(windowed=False):
    if os.name == "nt":
        return ROOT / ".venv" / "Scripts" / ("pythonw.exe" if windowed else "python.exe")
    return ROOT / ".venv" / "bin" / "python"


def version():
    text = (ROOT / "forge" / "__init__.py").read_text(encoding="utf-8")
    return text.split('__version__ = "')[1].split('"')[0]


def _get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "FORGE-Launcher"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def compare(expected, root):
    """expected: {Pfad: Git-SHA}. Liefert fehlende oder veränderte Dateien."""
    problems = []
    for name, sha in expected.items():
        file = Path(root) / name
        if not file.is_file():
            problems.append(f"fehlt: {name}")
        elif blob_sha(file.read_bytes()) != sha:
            problems.append(f"verändert: {name}")
    return problems


def verify():
    tree = json.loads(_get(f"https://api.github.com/repos/{REPO}/git/trees/main?recursive=1"))
    if tree.get("truncated"):
        raise RuntimeError("Dateiliste von GitHub unvollständig")
    expected = {e["path"]: e["sha"] for e in tree["tree"] if e["type"] == "blob" and e["path"] != "Chat.txt"}
    return compare(expected, ROOT)


def extract(data, root):
    """Entpackt ein GitHub-ZIP (ein Oberordner) sicher nach root."""
    root = Path(root).resolve()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for info in archive.infolist():
            name = info.filename.partition("/")[2]
            if not name or info.is_dir():
                continue
            target = (root / name).resolve()
            if not target.is_relative_to(root):
                raise ValueError(f"Unsicherer Pfad: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(info))


def update():
    if (ROOT / ".git").exists():
        raise RuntimeError("Git-Ordner erkannt: bitte mit git pull aktualisieren")
    extract(_get(f"https://github.com/{REPO}/archive/refs/heads/main.zip"), ROOT)


def bug_url(title, fields):
    body = "\n\n".join(f"## {name}\n{value}" for name, value in fields.items() if value)
    body += f"\n\nFORGE {version()} | {platform.system()} {platform.release()}"
    query = urllib.parse.urlencode({"title": title, "body": body[:5000]})
    return f"https://github.com/{REPO}/issues/new?{query}"
