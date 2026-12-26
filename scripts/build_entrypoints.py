#!/usr/bin/env python3
"""build_entrypoints.py — gera AGENTS.md e GEMINI.md a partir de skills/.

Fonte única: skills/*/SKILL.md (Markdown puro, neutro). Este script monta
os arquivos de entrada de cada ferramenta:

- AGENTS.md  — instruções lidas por várias ferramentas de código
               (Codex, OpenCode e outras que seguem a convenção AGENTS.md)
- GEMINI.md  — contexto de projeto do Gemini CLI

Uso:
    python3 scripts/build_entrypoints.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

HEADER = """# Cinematic Skills

Skills de cinematografia para agentes de IA. Fonte única em `skills/`;
este arquivo é gerado por `scripts/build_entrypoints.py` — não edite à mão,
edite a skill correspondente e rode o script de novo.

## Quando usar cada skill

{index}

---
"""


def parse_skill(path: Path) -> tuple[str, str, str]:
    text = path.read_text(encoding="utf-8")
    name, description, body = path.parent.name, "", text
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if match:
        front, body = match.groups()
        for line in front.splitlines():
            if line.startswith("name:"):
                name = line.split(":", 1)[1].strip()
            elif line.startswith("description:"):
                description = line.split(":", 1)[1].strip()
    return name, description, body.strip()


def main() -> None:
    skills = [parse_skill(p) for p in sorted(SKILLS_DIR.glob("*/SKILL.md"))]
    if not skills:
        raise SystemExit(f"Nenhuma skill encontrada em {SKILLS_DIR}")

    index = "\n".join(
        f"- **{name}** (`skills/{name}/SKILL.md`): {description}"
        for name, description, _ in skills
    )
    sections = []
    for name, _, body in skills:
        # Links relativos à pasta da skill viram relativos à raiz do repo
        body = body.replace("](reference.md)", f"](skills/{name}/reference.md)")
        body = body.replace("](../", "](skills/")
        sections.append(body)

    content = HEADER.format(index=index) + "\n\n---\n\n".join(sections) + "\n"
    for filename in ("AGENTS.md", "GEMINI.md"):
        (ROOT / filename).write_text(content, encoding="utf-8")
        print(f"OK: {filename} gerado com {len(skills)} skills.")


if __name__ == "__main__":
    main()
