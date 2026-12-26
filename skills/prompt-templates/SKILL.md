---
name: prompt-templates
description: Templates de prompt cinematográfico para geração de imagem e vídeo, combinando iluminação, color grading e câmera das outras skills.
---

# Prompt Templates

Templates reutilizáveis. Preencha os campos entre `{chaves}` e combine com as skills de [iluminação](../cinematic-lighting/SKILL.md), [color grading](../color-grading/SKILL.md) e [câmera](../camera-movement/SKILL.md).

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
