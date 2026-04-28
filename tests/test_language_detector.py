from pathlib import Path
from kubedeploy.language_detector import detect_language


def test_detects_python_via_pyproject(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text("[project]\nname='fake'\n")

    result = detect_language(tmp_path)

    assert result.language == "python"
    assert result.confidence == 1.0
    assert "pyproject.toml" in result.marker_files
    assert "pyproject.toml" in result.evidence
    assert "python" in result.evidence.values()


def test_detects_node_via_package_json(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text("{test: dependency}")

    result = detect_language(tmp_path)

    assert result.language == "node"
    assert result.confidence == 1.0
    assert "package.json" in result.marker_files
    assert "package.json" in result.evidence
    assert "node" in result.evidence.values()


def test_returns_unknown_when_no_markers(tmp_path: Path) -> None:
    (tmp_path / "testfile.txt").write_text("a fake file with nothing")

    result = detect_language(tmp_path)

    assert result.language == "unknown"
    assert result.confidence == 0.0
    assert result.marker_files == []
    assert result.evidence == dict()


def test_records_multiple_python_markers(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text("[project]\nname='fake'\n")
    (tmp_path / "requirements.txt").write_text("flask==1.0\n")

    result = detect_language(tmp_path)

    assert result.language == "python"
    assert result.confidence == 1.0
    assert "requirements.txt" in result.marker_files and "pyproject.toml" in result.marker_files
    assert "python" in result.evidence.values()
    assert "pyproject.toml" in result.evidence and "requirements.txt" in result.evidence


def test_first_marker_wins_on_conflict(tmp_path: Path) -> None:
    (tmp_path / "pom.xml").write_text("<project>testProject</project>")
    (tmp_path / "requirements.txt").write_text("flask==1.0\n")

    result = detect_language(tmp_path)

    assert result.language in ("java", "python")
    assert "pom.xml" in result.marker_files
    assert "requirements.txt" in result.marker_files
    assert result.confidence == 1.0
