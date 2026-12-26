# Changelog

## Não lançado

### Dados
- `data/metrics-v2/`: 17 vídeos medidos com colorfulness de Hasler-Süsstrunk. Comparação em `docs/comparacao-colorfulness.md` (correlação com saturação HSV: 0,85).
- Métricas reais de 17 vídeos de referência em `data/metrics/`, medidas na área útil do quadro.
- `style.md` com a tabela de cada vídeo e a média do conjunto.

### Scripts
- `build_style_md.py`: coluna de colorfulness adicionada à tabela.
- `tests/test_colorfulness.py`: testes da fórmula (vermelho puro, cinza, variedade). Rodar com `python3 -m unittest tests/test_colorfulness.py`.
- `analyze_video.py`: colorfulness de Hasler-Süsstrunk (`color.colorfulness_hs`, escala 0–255) como métrica principal de cor, implementada do zero a partir da fórmula pública; saturação média HSV mantida como campo separado para comparação com os JSON existentes. Ver `docs/referencias.md`.
- `analyze_video.py`: medição na área útil (`--crop`), luminância em 0 a 1 (Rec. 709), sombras e realces em %, score teal/laranja e fluxo óptico em px/frame na resolução original. Aceita vários vídeos de uma vez.
- `build_style_md.py`: gera tabelas de métricas por vídeo e média do conjunto, sem texto interpretativo.
- `run_all.sh`: pipeline completo a partir de `data/raw/`.

### Estrutura
- `CHANGELOG.md` e `style.md` na raiz.
- README reescrito com a seção de métricas e o fluxo de trabalho.

## 0.1.0

- Versão inicial: skills de luz, cor, câmera e prompts; scripts de métricas; geração de AGENTS.md e GEMINI.md; `install.sh`.
