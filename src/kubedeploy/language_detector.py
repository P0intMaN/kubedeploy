"""Detect the primary programming language of a repository."""

from pathlib import Path
from dataclasses import dataclass, field


@dataclass
class LanguageDetection:
    """The result of running language detection on a repository."""

    language: str
    confidence: float
    marker_files: list[str] = field(default_factory=list)
    evidence: dict[str, str] = field(default_factory=dict)


MARKERS = {
    "pyproject.toml": "python",
    "requirements.txt": "python",
    "package.json": "node",
    "go.mod": "go",
    "build.gradle": "java",
    "pom.xml": "java",
}


def detect_language(repo_path: Path) -> LanguageDetection:
    found_markers: list[str] = list()
    found_langs: list[str] = list()
    found_evidence: dict[str, str] = dict()

    for entry in repo_path.iterdir():
        if entry.is_file() and entry.name in MARKERS:
            found_markers.append(entry.name)
            found_langs.append(MARKERS[entry.name])
            found_evidence[entry.name] = MARKERS[entry.name]

    if not found_markers:
        return LanguageDetection(language="unknown", confidence=0.0)

    # if all language markers point to same language, easy.
    # if they conflict, tiebraker. For now, pick first.

    # TODO: handle marker conflicts (e.g. Python backend + Node frontend).
    # Options: prefer backend over frontend, prefer language with most markers,
    # or return all candidates and let the caller decide.
    return LanguageDetection(
        language=found_langs[0], confidence=1.0, marker_files=found_markers, evidence=found_evidence
    )


if __name__ == "__main__":
    result = detect_language(repo_path=Path("."))
    print(result)
