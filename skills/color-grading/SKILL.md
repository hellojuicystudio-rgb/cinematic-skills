---
name: color-grading
description: Color grading cinematográfico — paletas, contraste, saturação, curvas, skin tones e looks por gênero para vídeo, foto e prompts de geração.
---

# Color Grading

Use esta skill ao definir ou descrever o tratamento de cor de uma cena: looks, paletas, prompts de imagem/vídeo e análise de referências.

## Ordem de trabalho

1. **Correção**: exposição, balanço de branco, contraste base. Skin tone é a âncora — pele crível primeiro, estilo depois.
2. **Look**: paleta, curvas, saturação seletiva, split toning.
3. **Acabamento**: grão, vinheta, halation/bloom — com moderação.

## Looks clássicos

| Look | Características | Gênero |
|---|---|---|
| Teal & orange | Sombras ciano-azuladas, pele quente | Ação, blockbuster |
| Bleach bypass | Dessaturado, contraste alto, prata | Guerra, drama cru |
| Faded / lifted blacks | Pretos levantados, pastel | Indie, nostalgia |
| Kodachrome | Vermelhos e azuis saturados, contraste médio | Anos 50–70, viagem |
| Neon noir | Rosa/magenta + ciano, pretos profundos | Cyberpunk, noite urbana |
| Sépia quente | Monocromático âmbar | Faroeste, memória |
| Verde doentio | Dominante verde nas sombras e meios | Terror, distopia |
| Pastel suave | Baixo contraste, cores claras | Romance, infância |

## Regras práticas

- **Saturação seletiva**: proteja a pele; sature o ambiente. Pele supersaturada denuncia o grade.
- **Pretos**: crushed (puros) = peso e drama; lifted (levantados) = leveza e nostalgia. Escolha um e seja consistente.
- **Contraste em S**: curva suave nos meios-tons, ombros macios nos highlights para não estourar a pele.
- **Split toning**: sombras frias + highlights quentes é o atalho mais seguro para "cinema".
- **Paleta limitada**: 2–3 cores dominantes por cena. Se tudo é colorido, nada é.
- **Consistência**: o look se define na sequência, não no frame isolado.

## Vocabulário para prompts

- `teal and orange color grade`, `bleach bypass look`, `faded film look`, `lifted blacks`
- `muted colors`, `desaturated`, `rich saturated colors`, `pastel palette`
- `film grain`, `35mm film`, `anamorphic`, `halation`, `soft glow`
- `cinematic color grading`, `moody tones`, `warm highlights cool shadows`

## Métricas de referência

Ao analisar referências com `scripts/analyze_video.py`, observe:

- Saturação média (HSV): < 60 = dessaturado; 60–120 = natural; > 120 = saturado/vibrante.
- Luminância média e percentis: indicam high-key vs. low-key e nível de preto.
- Matiz dominante: revela a paleta (ex.: pico em ciano + pico em laranja = teal & orange).
