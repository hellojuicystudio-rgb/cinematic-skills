# Changelog

## Não lançado

### Dados
- Métricas reais de 17 vídeos de referência em `data/metrics/`, medidas na área útil do quadro.
- `style.md` com a tabela de cada vídeo e a média do conjunto.

### Scripts
- `analyze_video.py`: medição na área útil (`--crop`), luminância em 0 a 1 (Rec. 709), sombras e realces em %, score teal/laranja e fluxo óptico em px/frame na resolução original. Aceita vários vídeos de uma vez.
- `build_style_md.py`: gera tabelas de métricas por vídeo e média do conjunto, sem texto interpretativo.
- `run_all.sh`: pipeline completo a partir de `data/raw/`.

### Estrutura
- `CHANGELOG.md` e `style.md` na raiz.
- README reescrito com a seção de métricas e o fluxo de trabalho.

## 0.1.0

- Versão inicial: skills de luz, cor, câmera e prompts; scripts de métricas; geração de AGENTS.md e GEMINI.md; `install.sh`.
