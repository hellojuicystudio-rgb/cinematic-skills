"""Testes da métrica de colorfulness de Hasler-Süsstrunk.

Rodar a partir da raiz do repositório:
    python3 -m unittest tests/test_colorfulness.py
"""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from analyze_video import colorfulness_hs  # noqa: E402


class TestColorfulness(unittest.TestCase):
    def test_vermelho_puro_bate_com_formula(self):
        # rg = 1, yb = 0,5 -> média = √1,25; dispersão 0; C = 0,3·√1,25·255
        img = np.zeros((50, 50, 3), np.float32)
        img[..., 0] = 1.0
        self.assertAlmostEqual(colorfulness_hs(img), 0.3 * np.hypot(1, 0.5) * 255, places=4)

    def test_cinza_e_zero(self):
        img = np.full((50, 50, 3), 0.5, np.float32)
        self.assertAlmostEqual(colorfulness_hs(img), 0.0, places=6)

    def test_variedade_pontua_mais_que_monocromatica(self):
        mono = np.zeros((50, 50, 3), np.float32)
        mono[..., 0] = 1.0
        mix = np.zeros((50, 50, 3), np.float32)
        mix[:25, :, 0] = 1.0
        mix[25:, :, 2] = 1.0
        self.assertGreater(colorfulness_hs(mix), colorfulness_hs(mono))


if __name__ == "__main__":
    unittest.main()
