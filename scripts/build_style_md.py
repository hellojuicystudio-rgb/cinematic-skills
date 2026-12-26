#!/usr/bin/env python3
"""build_style_md.py — gera style.md com tabelas de métricas a partir dos JSON.

Lê os JSON produzidos por analyze_video.py e monta:
- uma tabela com as métricas de cada vídeo
- uma tabela com média, mínimo e máximo do conjunto

Só apresenta números medidos. Não há interpretação automática.

Uso:
    python3 scripts/build_style_md.py data/metrics/ -o style.md
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

# (rótulo, caminho no JSON, casas decimais)
COLUMNS = [
    ("Luminância média", ("luminance", "mean"), 3),
    ("Contraste (σ)", ("luminance", "contrast_std"), 3),
    ("Sombras %", ("luminance", "shadow_pct"), 1),
    ("Realces %", ("luminance", "highlight_pct"), 1),
    ("Colorfulness (H-S)", ("color", "colorfulness_hs"), 1),
    ("Saturação", ("color", "saturation"), 3),
    ("Temp. (R−B)", ("color", "warmth_r_minus_b"), 3),
    ("Teal/laranja", ("color", "teal_orange_score"), 1),
    ("Movimento (px/frame)", ("motion", "mean_px_per_frame"), 2),
]


def get(metrics: dict, path: tuple):
    value = metrics
    for key in path:
        value = value[key]
    return value


def build(files: list[Path]) -> str:
    rows, data = [], []
    for f in files:
        try:
            m = json.loads(f.read_text(encoding="utf-8"))
            values = [get(m, path) for _, path, _ in COLUMNS]
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Aviso: pulando {f.name} ({e})", file=sys.stderr)
            continue
        data.append(values)
        cells = [f"{v:.{d}f}" for v, (_, _, d) in zip(values, COLUMNS)]
        rows.append(f"| {m['video']} | {m['sampled_frames']} | " + " | ".join(cells) + " |")

    if not data:
        raise SystemExit("Erro: nenhum JSON válido encontrado.")

    header = "| Vídeo | Frames | " + " | ".join(label for label, _, _ in COLUMNS) + " |"
    sep = "|" + "---|" * (len(COLUMNS) + 2)

    agg_rows = []
    arr = np.array(data, dtype=float)
    for i, (label, _, d) in enumerate(COLUMNS):
        col = arr[:, i]
        agg_rows.append(f"| {label} | {col.mean():.{d}f} | {col.min():.{d}f} | {col.max():.{d}f} |")

    return (
        "---\n"
        "name: style\n"
        "description: Métricas medidas de cor, luz e movimento dos vídeos de referência\n"
        "---\n\n"
        "# Guia de estilo: métricas dos vídeos de referência\n\n"
        f"Gerado por `scripts/build_style_md.py` a partir de {len(data)} vídeo(s) em "
        "`data/metrics/`. Valores medidos, sem interpretação automática. "
        "Para regenerar, rode `scripts/analyze_video.py` e depois este script.\n\n"
        "## Valores por vídeo\n\n"
        f"{header}\n{sep}\n" + "\n".join(rows) + "\n\n"
        f"## Média do conjunto ({len(data)} vídeos)\n\n"
        "| Métrica | Média | Mín. | Máx. |\n|---|---|---|---|\n" + "\n".join(agg_rows) + "\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", type=Path, help="Pasta com JSON ou um JSON")
    parser.add_argument("-o", "--output", type=Path, default=Path("style.md"))
    args = parser.parse_args()

    if args.input.is_dir():
        files = sorted(args.input.glob("*.json"))
    elif args.input.exists():
        files = [args.input]
    else:
        sys.exit(f"Erro: não encontrado: {args.input}")
    if not files:
        sys.exit(f"Erro: nenhum JSON em {args.input} — rode analyze_video.py antes.")

    args.output.write_text(build(files), encoding="utf-8")
    print(f"OK: {args.output} gerado.")


if __name__ == "__main__":
    main()
