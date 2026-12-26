#!/usr/bin/env bash
# extract_frames.sh — extrai frames de um vídeo a N fps usando ffmpeg.
#
# Uso:
#   ./scripts/extract_frames.sh <video.mp4> [fps] [pasta_saida]
#
# Exemplos:
#   ./scripts/extract_frames.sh data/raw/referencia.mp4        # 1 fps
#   ./scripts/extract_frames.sh data/raw/referencia.mp4 2      # 2 fps
#   ./scripts/extract_frames.sh data/raw/referencia.mp4 0.5 frames/
set -euo pipefail

VIDEO="${1:?Uso: extract_frames.sh <video> [fps] [pasta_saida]}"
FPS="${2:-1}"
BASE="$(basename "$VIDEO")"
NAME="${BASE%.*}"
OUT="${3:-data/metrics/frames/${NAME}}"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "Erro: ffmpeg não encontrado. Instale com: sudo apt install ffmpeg (ou brew install ffmpeg)" >&2
  exit 1
fi

if [[ ! -f "$VIDEO" ]]; then
  echo "Erro: arquivo não encontrado: $VIDEO" >&2
  exit 1
fi

mkdir -p "$OUT"

ffmpeg -hide_banner -loglevel warning \
  -i "$VIDEO" \
  -vf "fps=${FPS}" \
  -q:v 2 \
  "${OUT}/frame_%05d.jpg"

COUNT="$(find "$OUT" -name 'frame_*.jpg' | wc -l)"
echo "OK: ${COUNT} frames extraídos a ${FPS} fps em ${OUT}/"
