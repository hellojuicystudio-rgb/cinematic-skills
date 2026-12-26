#!/usr/bin/env bash
# run_all.sh — analisa todos os vídeos de data/raw/ e regenera style.md.
#
# Uso:
#   ./scripts/run_all.sh            # fps 2, área útil padrão
#   ./scripts/run_all.sh 1 0,1,0,1  # fps 1, quadro inteiro (sem recorte)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

FPS="${1:-2}"
CROP_ARG=()
[[ -n "${2:-}" ]] && CROP_ARG=(--crop "$2")

shopt -s nullglob
VIDEOS=(data/raw/*.mp4 data/raw/*.mov data/raw/*.mkv data/raw/*.webm)
if [[ ${#VIDEOS[@]} -eq 0 ]]; then
  echo "Nenhum vídeo em data/raw/. Coloque os arquivos ali e rode de novo." >&2
  exit 1
fi

python3 scripts/analyze_video.py "${VIDEOS[@]}" --fps "$FPS" "${CROP_ARG[@]}" -o data/metrics
python3 scripts/build_entrypoints.py
python3 scripts/build_style_md.py data/metrics/ -o style.md
echo "Pronto: ${#VIDEOS[@]} vídeo(s) analisados, style.md atualizado."
