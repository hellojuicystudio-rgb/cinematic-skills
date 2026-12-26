#!/usr/bin/env python3
"""build_style_md.py — gera um guia de estilo (style.md) a partir das métricas.

Lê os JSON produzidos por analyze_video.py e traduz os números em
diretrizes de iluminação, cor e movimento, no vocabulário das skills.

Uso:
    python3 scripts/build_style_md.py data/metrics/ -o style.md
    python3 scripts/build_style_md.py data/metrics/referencia.json
"""

import argparse
import json
import sys
from pathlib import Path


def describe_luminance(mean: float, p10: float, p90: float) -> str:
    if mean >= 160:
        key = "high-key (claro, sombras mínimas)"
    elif mean <= 70:
        key = "low-key (predominância de sombra)"
    else:
        key = "clássico (equilibrado)"
    contrast = p90 - p10
    if contrast >= 160:
        contrast_desc = "contraste alto, pretos profundos"
    elif contrast >= 100:
        contrast_desc = "contraste médio"
    else:
        contrast_desc = "contraste baixo, imagem suave/faded"
    return f"{key}; {contrast_desc} (luminância média {mean:.0f}/255)"


def describe_saturation(mean: float) -> str:
    if mean < 60:
        return f"dessaturado (saturação média {mean:.0f}/255) — bleach bypass ou faded"
    if mean <= 120:
        return f"saturação natural ({mean:.0f}/255)"
    return f"saturado/vibrante ({mean:.0f}/255) — cores ricas, cuidado com a pele"


def describe_hue(degrees: int) -> str:
    ranges = [
        (15, "vermelho"), (45, "laranja/âmbar"), (75, "amarelo"),
        (105, "verde-amarelado"), (150, "verde"), (195, "ciano/teal"),
        (255, "azul"), (300, "roxo"), (345, "magenta/rosa"), (361, "vermelho"),
    ]
    for limit, name in ranges:
        if degrees < limit:
            return f"{name} (~{degrees}°)"
    return f"~{degrees}°"


def describe_flow(mean: float) -> str:
    if mean < 0.3:
        return f"câmera majoritariamente estática ou movimentos muito lentos (fluxo médio {mean:.2f})"
    if mean < 1.0:
        return f"movimentos suaves — dolly/tracking lento (fluxo médio {mean:.2f})"
    if mean < 2.5:
        return f"movimento moderado — tracking/handheld contido (fluxo médio {mean:.2f})"
    return f"muito movimento — handheld/ação (fluxo médio {mean:.2f})"


def section(metrics: dict) -> str:
    lum = metrics["luminance"]
    sat = metrics["saturation"]
    flow = metrics["optical_flow"]
    return f"""## {metrics['video']}

- **Iluminação/exposição**: {describe_luminance(lum['mean'], lum['p10'], lum['p90'])}
- **Cor**: {describe_saturation(sat['mean'])}; matiz dominante: {describe_hue(metrics['dominant_hue_degrees_mode'])}
- **Movimento**: {describe_flow(flow['mean_magnitude'])}
- **Dados**: {metrics['resolution']}, {metrics['duration_s']}s, {metrics['sampled_frames']} frames amostrados a {metrics['sample_fps']} fps
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Arquivo JSON ou pasta com JSONs de métricas")
    parser.add_argument("-o", "--output", type=Path, default=Path("style.md"),
                        help="Arquivo de saída (padrão: style.md)")
    args = parser.parse_args()

    if args.input.is_dir():
        files = sorted(args.input.glob("*.json"))
    elif args.input.exists():
        files = [args.input]
    else:
        sys.exit(f"Erro: não encontrado: {args.input}")
    if not files:
        sys.exit(f"Erro: nenhum JSON em {args.input} — rode analyze_video.py antes.")

    sections = []
    for f in files:
        try:
            sections.append(section(json.loads(f.read_text(encoding="utf-8"))))
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Aviso: pulando {f.name} ({e})", file=sys.stderr)

    content = (
        "# Guia de Estilo\n\n"
        "Gerado automaticamente a partir das métricas em `data/metrics/` "
        "por `scripts/build_style_md.py`. Interprete junto das skills de "
        "iluminação, color grading e câmera.\n\n"
        + "\n".join(sections)
    )
    args.output.write_text(content, encoding="utf-8")
    print(f"OK: {args.output} gerado a partir de {len(sections)} vídeo(s).")


if __name__ == "__main__":
    main()
