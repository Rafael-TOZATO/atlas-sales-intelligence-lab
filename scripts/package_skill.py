#!/usr/bin/env python3
"""Build the complete Agensi product ZIP: React application + Agent Skill."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist" / "insights-playground-52-agensi.zip"
ROOT_FILES = [
    "README.md",
    ".gitignore",
    ".prettierignore",
    ".prettierrc",
    "SKILL.md",
    "AGENTS.md",
    "package.json",
    "bun.lock",
    "bunfig.toml",
    "vite.config.ts",
    "vitest.config.ts",
    "tsconfig.json",
    "eslint.config.js",
    "components.json",
    "atlas-vendas.csv",
    "1795618315052.gif",
]
DIRECTORIES = ["src", "public", "scripts", "tests", "docs"]
EXCLUDED_PARTS = {"node_modules", ".git", "dist", "__pycache__", ".next", ".output"}
EXCLUDED_NAMES = {".env", ".env.local", ".env.production", ".DS_Store"}


def included_files():
    files = {ROOT / name for name in ROOT_FILES}
    for directory in DIRECTORIES:
        base = ROOT / directory
        if base.exists():
            files.update(path for path in base.rglob("*") if path.is_file())
    result = []
    for path in files:
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        if any(part in EXCLUDED_PARTS for part in relative.parts):
            continue
        if path.name in EXCLUDED_NAMES or path.name.startswith(".env."):
            continue
        result.append(path)
    return sorted(result)


def main():
    files = included_files()
    missing = [name for name in ROOT_FILES if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("Arquivos obrigatórios ausentes: " + ", ".join(missing))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            archive.write(path, arcname=Path("insights-playground-52") / path.relative_to(ROOT))
    print(f"Pacote completo criado: {OUTPUT} ({OUTPUT.stat().st_size} bytes; {len(files)} arquivos)")


if __name__ == "__main__":
    main()
