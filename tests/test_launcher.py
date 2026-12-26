import io
import zipfile

import pytest

from launcher import core


def test_compare_detects_changes(tmp_path):
    (tmp_path / "a").write_bytes(b"x")
    assert core.compare({"a": core.blob_sha(b"x")}, tmp_path) == []
    assert core.compare({"a": core.blob_sha(b"y"), "b": "0"}, tmp_path) == ["verändert: a", "fehlt: b"]


def test_extract_rejects_path_escape(tmp_path):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as archive:
        archive.writestr("repo/../evil.txt", "x")
    with pytest.raises(ValueError):
        core.extract(data.getvalue(), tmp_path / "app")


def test_bug_url_contains_fields():
    assert "issues/new?title=Absturz" in core.bug_url("Absturz", {"Beschreibung": "x"})
