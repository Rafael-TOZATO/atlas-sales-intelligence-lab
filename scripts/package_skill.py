#!/usr/bin/env python3
"""Build a clean Agensi Agent Skill ZIP without application data or dependencies."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist" / "insights-playground-52-agensi.zip"
INCLUDE = [
    "SKILL.md",
    "scripts/insights_analyzer.py",
    "docs/quickstart.md",
    "docs/example-session.md",
    "docs/data-dictionary.md",
    "docs/metrics-methodology.md",
    "docs/security.md",
]


def main() -> None:
    missing = [item for item in INCLUDE if not (ROOT / item).is_file()]
    if missing:
        raise SystemExit("Arquivos ausentes: " + ", ".join(missing))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for item in INCLUDE:
            archive.write(ROOT / item, arcname=item)
    print(f"Pacote criado: {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
