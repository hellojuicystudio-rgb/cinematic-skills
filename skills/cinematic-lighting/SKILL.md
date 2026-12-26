---
name: cinematic-lighting
description: Iluminação cinematográfica — esquemas de luz, ratios de contraste, temperatura de cor, direção e qualidade da luz para fotografia, vídeo e prompts de geração de imagem/vídeo.
---

# Cinematic Lighting

Use esta skill ao descrever, analisar ou gerar cenas com iluminação de cinema: prompts de imagem/vídeo, direção de fotografia, análise de referências.

## Princípios

1. **Motivação**: toda luz tem uma fonte plausível na cena (janela, abajur, neon, lua). Luz sem motivação parece render 3D.
2. **Contraste conta a história**: ratio baixo (2:1) = leve, comercial, comédia. Ratio alto (8:1+) = drama, noir, tensão.
3. **Uma luz dominante**: key light define direção e sombras; o resto apoia (fill, rim/back, practicals).
4. **Temperatura separa planos**: quente no sujeito + frio no fundo (ou o inverso) cria profundidade sem precisar de desfoque.

## Esquemas clássicos

| Esquema | Descrição | Uso típico |
|---|---|---|
| Rembrandt | Key a 45° lateral e acima; triângulo de luz na bochecha sombreada | Retrato dramático |
| Split | Metade do rosto iluminada, metade em sombra | Conflito, dualidade |
| Butterfly | Key frontal e alta, sombra sob o nariz | Glamour, beleza |
| Loop | Key a ~30°, sombra do nariz em loop | Retrato natural |
| Chiaroscuro | Contraste extremo, grandes áreas de preto | Noir, suspense |
| High-key | Tudo claro, sombras mínimas | Comercial, comédia, infância |
| Low-key | Predominância de sombra, pontos de luz | Terror, thriller |
| Neon/noite urbana | Practicals coloridas (rosa, ciano), pele com reflexo | Cyberpunk, noite na cidade |
| Golden hour | Sol baixo, quente, sombras longas | Romance, nostalgia |
| Blue hour | Céu azul profundo, practicals quentes acesas | Melancolia, transição |

## Vocabulário para prompts

- Direção: `side-lit`, `backlit`, `rim light`, `top light`, `underlighting`, `window light`
- Qualidade: `soft diffused light`, `hard direct sunlight`, `volumetric light`, `god rays`, `practical lights`
- Atmosfera: `haze`, `fog`, `dust particles in light beam`, `lens flare`
- Contraste: `low-key lighting`, `high contrast`, `deep shadows`, `crushed blacks`

## Regras práticas

- Descreva a luz antes do sujeito no prompt quando o look importa mais que o objeto.
- Combine no máximo duas temperaturas de cor dominantes por cena.
- Sombra dura = fonte pequena/distante (sol, spotlight). Sombra suave = fonte grande/difusa (janela nublada, softbox).
- Para noite crível: fundo 2–3 stops abaixo do sujeito, practicals visíveis justificando a luz.

Valores numéricos, ratios e temperaturas detalhadas: veja [reference.md](reference.md).
