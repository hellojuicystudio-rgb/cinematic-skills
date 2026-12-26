#!/usr/bin/env bash
# install.sh — instala as skills no diretório global de cada ferramenta.
#
# Uso:
#   ./install.sh              # detecta as ferramentas instaladas e copia
#   ./install.sh claude       # só Claude (~/.claude/skills)
#   ./install.sh codex        # só Codex (~/.codex) — AGENTS.md global
#   ./install.sh gemini       # só Gemini CLI (~/.gemini) — GEMINI.md global
#   ./install.sh opencode     # só OpenCode (~/.config/opencode) — AGENTS.md
#
# Sem argumentos, instala apenas onde o diretório da ferramenta já existe.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="${1:-auto}"
INSTALLED=0

install_claude() {
  local dest="$HOME/.claude/skills"
  mkdir -p "$dest"
  cp -R "$ROOT/skills/." "$dest/"
  echo "Claude: skills copiadas para $dest"
  INSTALLED=1
}

install_agents_md() {
  local tool="$1" dest="$2"
  mkdir -p "$dest"
  cp "$ROOT/AGENTS.md" "$dest/AGENTS.md"
  echo "$tool: AGENTS.md copiado para $dest/AGENTS.md"
  INSTALLED=1
}

install_gemini() {
  local dest="$HOME/.gemini"
  mkdir -p "$dest"
  cp "$ROOT/GEMINI.md" "$dest/GEMINI.md"
  echo "Gemini CLI: GEMINI.md copiado para $dest/GEMINI.md"
  INSTALLED=1
}

# Garante que AGENTS.md/GEMINI.md estejam atualizados a partir de skills/
if command -v python3 >/dev/null 2>&1; then
  python3 "$ROOT/scripts/build_entrypoints.py" >/dev/null
fi

case "$TARGET" in
  claude)   install_claude ;;
  codex)    install_agents_md "Codex" "$HOME/.codex" ;;
  gemini)   install_gemini ;;
  opencode) install_agents_md "OpenCode" "$HOME/.config/opencode" ;;
  auto)
    [[ -d "$HOME/.claude" ]] && install_claude
    [[ -d "$HOME/.codex" ]] && install_agents_md "Codex" "$HOME/.codex"
    [[ -d "$HOME/.gemini" ]] && install_gemini
    [[ -d "$HOME/.config/opencode" ]] && install_agents_md "OpenCode" "$HOME/.config/opencode"
    if [[ "$INSTALLED" -eq 0 ]]; then
      echo "Nenhuma ferramenta detectada (~/.claude, ~/.codex, ~/.gemini, ~/.config/opencode)."
      echo "Rode com o nome da ferramenta: ./install.sh claude|codex|gemini|opencode"
      exit 1
    fi
    ;;
  *)
    echo "Uso: ./install.sh [claude|codex|gemini|opencode]" >&2
    exit 1
    ;;
esac

echo "Pronto."
