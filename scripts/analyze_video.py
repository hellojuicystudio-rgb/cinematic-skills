#!/usr/bin/env python3
"""analyze_video.py — métricas reais de cor, luz e movimento de um vídeo.

Amostra frames ao longo do vídeo, recorta a área útil (região central, para
excluir overlays de interface quando o vídeo é uma captura de tela) e calcula:

- luminância (Rec. 709, escala 0 a 1): média, contraste (desvio-padrão),
  % de sombras (< 0,15) e % de realces (> 0,85)
- temperatura: média de R − B (escala −1 a 1; positivo = quente)
- colorfulness de Hasler-Süsstrunk (métrica principal de cor): dispersão e
  média dos canais oponentes rg = R−G e yb = ½(R+G)−B, em escala 0–255
- saturação média (HSV, 0 a 1), mantida para comparação com JSON antigos
- score teal/laranja: % de pixels em matiz de teal ou de laranja saturado
- movimento: magnitude média do fluxo óptico entre frames amostrados (px/frame,
  na resolução original do vídeo)

Uso:
    python3 scripts/analyze_video.py data/raw/referencia.mp4
    python3 scripts/analyze_video.py data/raw/referencia.mp4 --fps 2 --crop 0,1,0,1
    python3 scripts/analyze_video.py data/raw/*.mp4 -o data/metrics/

Requer: opencv-python, numpy  (pip install opencv-python numpy)
"""

import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np

# Recorte padrão: x de 5% a 72%, y de 8% a 66% do quadro.
# Exclui coluna de ícones à direita, barra inferior de legenda e topo.
DEFAULT_CROP = (0.05, 0.72, 0.08, 0.66)


def parse_crop(text: str) -> tuple[float, float, float, float]:
    try:
        x0, x1, y0, y1 = (float(v) for v in text.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError("use x0,x1,y0,y1 (frações entre 0 e 1)")
    if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
        raise argparse.ArgumentTypeError("valores fora do intervalo ou invertidos")
    return x0, x1, y0, y1


def crop_frame(frame: np.ndarray, crop: tuple[float, float, float, float]) -> np.ndarray:
    h, w = frame.shape[:2]
    x0, x1, y0, y1 = crop
    return frame[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]


def colorfulness_hs(rgb: np.ndarray) -> float:
    """Colorfulness de Hasler & Süsstrunk (2003), escrita do zero.

    A partir da descrição matemática pública do método: decompõe a imagem
    nos canais oponentes rg = R − G e yb = ½(R + G) − B e combina a
    dispersão (desvio-padrão) e a média de cada canal:

        C = √(σ_rg² + σ_yb²) + 0,3 · √(μ_rg² + μ_yb²)

    Diferente da saturação média HSV — que mede, pixel a pixel, o quanto a
    cor se afasta do cinza — a colorfulness também enxerga a variedade de
    cores da cena: uma imagem com muitas cores distintas pontua mais que
    uma monocromática igualmente saturada.

    `rgb` em float 0–1; o retorno é multiplicado por 255 para ficar na
    escala clássica do artigo (cinza ≈ 0; imagens naturais coloridas
    costumam ficar entre ~15 e ~80).
    """
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    rg = r - g
    yb = 0.5 * (r + g) - b
    dispersao = np.hypot(rg.std(), yb.std())
    media = np.hypot(rg.mean(), yb.mean())
    return float((dispersao + 0.3 * media) * 255.0)


def frame_stats(bgr: np.ndarray) -> dict:
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV).astype(np.float32)
    lum = 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]
    h = hsv[..., 0] * 2  # OpenCV dá 0–179; converte para graus 0–358
    s = hsv[..., 1] / 255.0
    teal = (h >= 170) & (h <= 200) & (s > 0.15)
    orange = (h >= 10) & (h <= 40) & (s > 0.25)
    return {
        "lum": float(lum.mean()),
        "contrast": float(lum.std()),
        "sat": float(s.mean()),
        "colorfulness": colorfulness_hs(rgb),
        "warmth": float((rgb[..., 0] - rgb[..., 2]).mean()),
        "shadow": float((lum < 0.15).mean() * 100),
        "highlight": float((lum > 0.85).mean() * 100),
        "teal_orange": float((teal | orange).mean() * 100),
    }


def analyze(video_path: Path, sample_fps: float, crop: tuple) -> dict:
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise SystemExit(f"Erro: não consegui abrir {video_path}")

    src_fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    step = max(1, round(src_fps / sample_fps))

    stats, flows = [], []
    prev_gray = None
    idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if idx % step == 0:
            area = crop_frame(frame, crop)  # sem reescalonar: movimento em px reais da área
            stats.append(frame_stats(area))
            gray = cv2.cvtColor(area, cv2.COLOR_BGR2GRAY)
            if prev_gray is not None:
                flow = cv2.calcOpticalFlowFarneback(prev_gray, gray, None, 0.5, 3, 15, 3, 5, 1.2, 0)
                flows.append(float(np.linalg.norm(flow, axis=2).mean()))
            prev_gray = gray
        idx += 1
    cap.release()

    if not stats:
        raise SystemExit("Erro: nenhum frame amostrado (vídeo vazio ou corrompido?)")

    def mean(key: str) -> float:
        return float(np.mean([s[key] for s in stats]))

    flow = np.array(flows) if flows else np.array([0.0])
    return {
        "video": video_path.name,
        "resolution": f"{width}x{height}",
        "duration_s": round(total / src_fps, 2),
        "sampled_frames": len(stats),
        "sample_fps": sample_fps,
        "crop": {"x0": crop[0], "x1": crop[1], "y0": crop[2], "y1": crop[3]},
        "luminance": {
            "mean": round(mean("lum"), 4),
            "contrast_std": round(mean("contrast"), 4),
            "shadow_pct": round(mean("shadow"), 2),
            "highlight_pct": round(mean("highlight"), 2),
        },
        "color": {
            "colorfulness_hs": round(mean("colorfulness"), 2),
            "saturation": round(mean("sat"), 4),
            "warmth_r_minus_b": round(mean("warmth"), 4),
            "teal_orange_score": round(mean("teal_orange"), 2),
        },
        "motion": {
            "mean_px_per_frame": round(float(flow.mean()), 3),
            "std_px_per_frame": round(float(flow.std()), 3),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("videos", nargs="+", type=Path, help="Um ou mais vídeos de referência")
    parser.add_argument("--fps", type=float, default=2.0, help="Frames amostrados por segundo (padrão: 2)")
    parser.add_argument("--crop", type=parse_crop, default=DEFAULT_CROP,
                        help="Área útil x0,x1,y0,y1 em frações (padrão: 0.05,0.72,0.08,0.66; use 0,1,0,1 para o quadro inteiro)")
    parser.add_argument("-o", "--out-dir", type=Path, default=Path("data/metrics"),
                        help="Pasta de saída dos JSON (padrão: data/metrics)")
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    for video in args.videos:
        if not video.exists():
            print(f"Aviso: arquivo não encontrado, pulando: {video}", file=sys.stderr)
            continue
        metrics = analyze(video, args.fps, args.crop)
        out = args.out_dir / f"{video.stem}.json"
        out.write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"OK: {video.name} -> {out}")


if __name__ == "__main__":
    main()
