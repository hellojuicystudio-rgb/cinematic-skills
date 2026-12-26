# Cinematic Lighting — Referência

Tabelas e valores detalhados para a skill [cinematic-lighting](SKILL.md).

## Ratios de contraste (key : fill)

| Ratio | Stops de diferença | Sensação | Uso |
|---|---|---|---|
| 1:1 | 0 | Plano, sem modelagem | Documento, flat lay |
| 2:1 | 1 | Suave, natural | Comédia, comercial, lifestyle |
| 4:1 | 2 | Modelado, clássico | Drama leve, retrato |
| 8:1 | 3 | Dramático | Thriller, noir moderno |
| 16:1 | 4 | Extremo | Chiaroscuro, terror |

## Temperatura de cor (Kelvin)

| Fonte | Kelvin | Caráter |
|---|---|---|
| Vela / chama | 1800–2000K | Íntimo, antigo |
| Tungstênio / lâmpada quente | 2700–3200K | Interior acolhedor |
| Golden hour | 3000–4000K | Nostálgico |
| Fluorescente / escritório | 4000–5000K | Frio, institucional |
| Luz do dia / nublado | 5500–6500K | Neutro |
| Sombra aberta / blue hour | 7000–10000K | Frio, melancólico |
| Neon rosa/ciano | — (cor, não Kelvin) | Urbano, noturno |

Regra de separação: diferença de ≥1500K entre sujeito e fundo já cria profundidade perceptível.

## Exposição por plano (referência em stops, sujeito = 0)

| Elemento | High-key | Clássico | Low-key |
|---|---|---|---|
| Sujeito (key) | 0 | 0 | 0 |
| Fill | −1 | −2 | −3 a −4 |
| Fundo | 0 a +1 | −1 a −2 | −3 a −5 |
| Practicals | — | 0 a +1 | +1 a +2 (pontos de luz) |
| Rim/back | +0.5 | +1 | +1 a +2 |

## Dureza da sombra

| Fonte | Ângulo aparente | Sombra |
|---|---|---|
| Sol direto | Pequeno | Dura, borda definida |
| Spotlight / fresnel | Pequeno–médio | Dura a média |
| Janela com sol | Médio | Média |
| Janela nublada / softbox grande | Grande | Suave, transição longa |
| Céu nublado aberto | Enorme | Quase sem sombra direcional |

## Checklist de análise de referência

Ao analisar um frame/vídeo de referência, registre:

1. Direção da key (relógio: 12h = atrás, 3h/9h = lateral, 6h = frontal).
2. Ratio estimado (compare luminância média do lado iluminado vs. sombra do rosto/sujeito).
3. Temperaturas dominantes (quente/frio e onde cada uma está).
4. Practicals visíveis e o que elas justificam.
5. Nível de preto: pretos puros (crushed) ou levantados (lifted/faded)?
6. Highlights: estourados com bloom ou contidos?

Os scripts em `../../scripts/` automatizam parte disso: luminância média e distribuição (proxy de ratio e high/low-key) e saturação média por frame.
