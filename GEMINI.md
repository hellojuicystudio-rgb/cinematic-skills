# Cinematic Skills

Skills de cinematografia para agentes de IA. Fonte única em `skills/`;
este arquivo é gerado por `scripts/build_entrypoints.py` — não edite à mão,
edite a skill correspondente e rode o script de novo.

## Quando usar cada skill

- **camera-movement** (`skills/camera-movement/SKILL.md`): Movimento de câmera cinematográfico — dolly, pan, tilt, tracking, handheld, lentes, enquadramento e ritmo para vídeo e prompts de geração.
- **cinematic-lighting** (`skills/cinematic-lighting/SKILL.md`): Iluminação cinematográfica — esquemas de luz, ratios de contraste, temperatura de cor, direção e qualidade da luz para fotografia, vídeo e prompts de geração de imagem/vídeo.
- **color-grading** (`skills/color-grading/SKILL.md`): Color grading cinematográfico — paletas, contraste, saturação, curvas, skin tones e looks por gênero para vídeo, foto e prompts de geração.
- **prompt-templates** (`skills/prompt-templates/SKILL.md`): Templates de prompt cinematográfico para geração de imagem e vídeo, combinando iluminação, color grading e câmera das outras skills.

---
# Camera Movement

Use esta skill ao planejar ou descrever câmera: shots, movimentos, lentes e enquadramento para vídeo, animação e prompts de geração.

## Movimentos e o que comunicam

| Movimento | Descrição | Efeito |
|---|---|---|
| Static / locked-off | Câmera fixa | Observação, tensão contida, comédia seca |
| Pan | Rotação horizontal | Revelar espaço, seguir ação |
| Tilt | Rotação vertical | Escala, reverência ou ameaça |
| Dolly in / push-in | Aproximar fisicamente | Intimidade, realização, tensão crescente |
| Dolly out / pull-back | Afastar | Isolamento, contexto, encerramento |
| Tracking / lateral | Acompanhar ao lado | Jornada, energia, perfil |
| Arc / orbit | Girar ao redor do sujeito | Heroísmo, vertigem, revelação |
| Crane / jib | Subir/descer com deslocamento | Grandiosidade, transição de escala |
| Handheld | Na mão, tremor orgânico | Urgência, documentário, caos |
| Steadicam / gimbal | Fluido seguindo o sujeito | Imersão, long take |
| Whip pan | Pan rápido com borrão | Transição energética |
| Rack focus | Trocar foco entre planos | Redirecionar atenção sem cortar |
| Zoom | Mudar focal sem mover a câmera | Observação distante; zoom rápido = choque (anos 70) |
| Dolly zoom (Vertigo) | Dolly + zoom inverso | Desorientação, vertigem psicológica |

## Lentes (focal equivalente)

| Focal | Caráter | Uso |
|---|---|---|
| 14–24mm | Grande-angular, distorção nas bordas | Espaço, exagero, arquitetura |
| 35mm | Natural, contexto + sujeito | Padrão narrativo moderno |
| 50mm | Próxima do olho humano | Diálogo, retrato ambiental |
| 85mm | Compressão leve, fundo suave | Retrato, close |
| 135mm+ | Compressão forte, fundo achatado | Voyeurismo, isolamento na multidão |

## Enquadramento

- **Regra dos terços** para composição; **centro** para simetria, poder ou desconforto (Kubrick/Wes Anderson).
- **Headroom**: pouco = pressão; muito = vulnerabilidade.
- **Olhar**: espaço na direção do olhar (looking room); quebrar a regra = tensão.
- **Planos**: extreme wide (contexto) → wide → medium → close-up → extreme close-up (detalhe/emoção). Corte para close = ênfase.
- **Ângulo**: low angle engrandece; high angle diminui; eye-level iguala.

## Ritmo

- Movimento lento + take longo = contemplação. Corte rápido + handheld = adrenalina.
- Mova a câmera **com** a ação ou **contra** ela — nunca sem motivo.
- Comece e termine o movimento em quadros compostos (o editor agradece).

## Vocabulário para prompts

- `slow dolly in`, `tracking shot`, `handheld camera`, `static locked-off shot`
- `low angle shot`, `overhead shot`, `close-up`, `wide establishing shot`
- `shallow depth of field`, `deep focus`, `anamorphic lens`, `35mm film grain`
- `one continuous take`, `whip pan transition`, `rack focus`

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

Valores numéricos, ratios e temperaturas detalhadas: veja [reference.md](skills/cinematic-lighting/reference.md).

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

---

# Prompt Templates

Templates reutilizáveis. Preencha os campos entre `{chaves}` e combine com as skills de [iluminação](skills/cinematic-lighting/SKILL.md), [color grading](skills/color-grading/SKILL.md) e [câmera](skills/camera-movement/SKILL.md).

## Estrutura base

```text
{sujeito e ação}, {ambiente}, {iluminação}, {paleta/grade},
{enquadramento e lente}, {movimento de câmera}, cinematic, {formato}
```

Ordem importa: o que vem primeiro pesa mais. Para look forte, iluminação e grade logo após o sujeito.

## Imagem — retrato dramático

```text
{personagem} in {ambiente}, Rembrandt lighting, single window light source,
deep shadows, warm skin tones against cool blue background,
85mm lens, shallow depth of field, cinematic color grading, film grain,
photorealistic, 16:9
```

## Imagem — noite urbana / neon

```text
{sujeito} on a rainy {cidade} street at night, neon signs in pink and cyan,
reflections on wet asphalt, practical lights, low-key lighting, haze,
35mm lens, anamorphic, neon noir color grade, cinematic still
```

## Imagem — golden hour

```text
{sujeito} in {paisagem} at golden hour, low warm sunlight, long shadows,
backlit with rim light, lens flare, faded film look, lifted blacks,
50mm lens, nostalgic cinematic photography
```

## Vídeo — push-in de tensão

```text
Slow dolly in on {personagem} sitting alone in {ambiente},
single practical lamp, chiaroscuro lighting, dust particles in the light beam,
muted desaturated colors, static background, 35mm film grain,
one continuous take, cinematic
```

## Vídeo — tracking de jornada

```text
Tracking shot following {personagem} walking through {ambiente},
handheld with subtle organic shake, natural window light,
teal and orange color grade, shallow depth of field,
cinematic, 24fps motion
```

## Vídeo — establishing shot

```text
Wide establishing shot of {local}, {hora do dia}, volumetric fog,
slow crane movement rising above the scene, epic scale,
muted cinematic palette, anamorphic lens flare
```

## Negativos úteis (quando o gerador aceita)

```text
cartoon, CGI render, video game, oversaturated, flat lighting,
amateur snapshot, deformed hands, watermark, text
```

## Checklist antes de gerar

1. A luz tem fonte motivada na cena?
2. A paleta tem no máximo 2–3 cores dominantes?
3. Enquadramento e lente combinam com a emoção?
4. Movimento de câmera tem motivo narrativo?
5. Formato (16:9, 2.39:1, 9:16) definido?
