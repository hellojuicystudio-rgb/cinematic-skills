#!/usr/bin/env python3
"""analyze_video.py — métricas visuais de um vídeo de referência.

Calcula, amostrando frames ao longo do vídeo:
- luminância média e percentis (proxy de high-key/low-key e nível de preto)
- saturação média (HSV) e matiz dominante (paleta)
- magnitude média do fluxo óptico (quantidade de movimento de câmera/cena)

Uso:
    python3 scripts/analyze_video.py data/raw/referencia.mp4
    python3 scripts/analyze_video.py data/raw/referencia.mp4 --fps 2 -o data/metrics/

Requer: opencv-python, numpy  (pip install opencv-python numpy)
"""

import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np


def analyze(video_path: Path, sample_fps: float) -> dict:
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise SystemExit(f"Erro: não consegui abrir {video_path}")

    src_fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    step = max(1, round(src_fps / sample_fps))

    luminance_means, saturations, hues = [], [], []
    flow_magnitudes = []
    prev_gray = None
    frame_idx = 0
    sampled = 0

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if frame_idx % step == 0:
            small = cv2.resize(frame, (320, 180))
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)

            luminance_means.append(float(gray.mean()))
            saturations.append(float(hsv[:, :, 1].mean()))
            # Matiz dominante: histograma ponderado pela saturação
            hist = cv2.calcHist([hsv], [0], None, [18], [0, 180]).flatten()
            hues.append(int(hist.argmax()) * 10)  # graus aprox. (OpenCV: 0-179)

            if prev_gray is not None:
                flow = cv2.calcOpticalFlowFarneback(
                    prev_gray, gray, None, 0.5, 3, 15, 3, 5, 1.2, 0
                )
                magnitude = np.sqrt(flow[..., 0] ** 2 + flow[..., 1] ** 2)
                flow_magnitudes.append(float(magnitude.mean()))
            prev_gray = gray
            sampled += 1
        frame_idx += 1

    cap.release()
    if sampled == 0:
        raise SystemExit("Erro: nenhum frame amostrado (vídeo vazio ou corrompido?)")

    lum = np.array(luminance_means)
    sat = np.array(saturations)
    flow = np.array(flow_magnitudes) if flow_magnitudes else np.array([0.0])

    return {
        "video": video_path.name,
        "resolution": f"{width}x{height}",
        "source_fps": round(src_fps, 2),
        "duration_s": round(total_frames / src_fps, 2) if src_fps else None,
        "sampled_frames": sampled,
        "sample_fps": sample_fps,
        "luminance": {
            "mean": round(float(lum.mean()), 1),
            "p10": round(float(np.percentile(lum, 10)), 1),
            "p50": round(float(np.percentile(lum, 50)), 1),
            "p90": round(float(np.percentile(lum, 90)), 1),
            "std": round(float(lum.std()), 1),
        },
        "saturation": {
            "mean": round(float(sat.mean()), 1),
            "p50": round(float(np.percentile(sat, 50)), 1),
            "p90": round(float(np.percentile(sat, 90)), 1),
        },
        "dominant_hue_degrees_mode": int(max(set(hues), key=hues.count)),
        "optical_flow": {
            "mean_magnitude": round(float(flow.mean()), 3),
            "p90_magnitude": round(float(np.percentile(flow, 90)), 3),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path, help="Vídeo de referência (MP4 etc.)")
    parser.add_argument("--fps", type=float, default=1.0, help="Frames amostrados por segundo (padrão: 1)")
    parser.add_argument("-o", "--out-dir", type=Path, default=Path("data/metrics"),
                        help="Pasta de saída do JSON (padrão: data/metrics)")
    args = parser.parse_args()

    if not args.video.exists():
        sys.exit(f"Erro: arquivo não encontrado: {args.video}")

    metrics = analyze(args.video, args.fps)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    out_file = args.out_dir / f"{args.video.stem}.json"
    out_file.write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"OK: métricas de {args.video.name} salvas em {out_file}")
    print(json.dumps(metrics, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
