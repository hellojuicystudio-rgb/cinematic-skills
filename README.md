# Cinematic Skills

Skills de cinematografia para agentes de IA: iluminação, color grading, movimento de câmera e templates de prompt. Inclui scripts que medem vídeos de referência reais (luz, cor, movimento) e geram um guia de estilo (`style.md`) com as métricas.

O conteúdo é **Markdown puro e neutro**, sem recursos exclusivos de nenhuma ferramenta. Uma fonte (`skills/`), vários formatos de entrada:

| Ferramenta | Arquivo de entrada |
|---|---|
| Claude e outras com suporte a skills | `skills/*/SKILL.md` |
| Codex, OpenCode e outras que leem AGENTS.md | `AGENTS.md` (gerado) |
| Gemini CLI | `GEMINI.md` (gerado) |
| Qualquer chat | Este README é o índice. Abra a skill e cole o conteúdo |

`AGENTS.md` e `GEMINI.md` são gerados a partir de `skills/`:

```bash
python3 scripts/build_entrypoints.py
```

Para instalar na localização global de cada ferramenta:

```bash
./install.sh            # detecta as ferramentas instaladas
./install.sh claude     # ou: codex | gemini | opencode
```

## Skills: quando usar cada uma

| Skill | Quando usar |
|---|---|
| [cinematic-lighting](skills/cinematic-lighting/SKILL.md) | Descrever ou analisar luz: esquemas, ratios, temperatura, direção e qualidade. Tabelas em [reference.md](skills/cinematic-lighting/reference.md), lido sob demanda |
| [color-grading](skills/color-grading/SKILL.md) | Definir o tratamento de cor: paletas, contraste, saturação, curvas, skin tones e looks por gênero |
| [camera-movement](skills/camera-movement/SKILL.md) | Planejar câmera: movimentos, lentes, enquadramento e ritmo de corte |
| [prompt-templates](skills/prompt-templates/SKILL.md) | Montar prompts de imagem e vídeo combinando luz, grade e câmera |

## Métricas de referência

Os scripts medem vídeos de referência e produzem números reais, sem interpretação:

- **Luz:** luminância média (Rec. 709, 0 a 1), contraste (desvio-padrão), % de sombras e % de realces
- **Cor:** saturação, temperatura (R−B) e score teal/laranja
- **Movimento:** fluxo óptico médio entre frames (px/frame)

Por padrão a medição usa a **área útil** do quadro (`--crop 0.05,0.72,0.08,0.66`), que exclui bordas e sobreposições quando o vídeo é uma captura de tela. Para medir o quadro inteiro, use `--crop 0,1,0,1`.

Os dados medidos dos 17 vídeos de referência estão em [`data/metrics/`](data/metrics/) e o resumo está em [`style.md`](style.md).

## Fluxo de trabalho

1. Coloque os vídeos de referência em `data/raw/`. Arquivos grandes ficam fora do Git (veja `.gitignore`); nesse caso, deixe um `.txt` com o link de origem.
2. Rode tudo de uma vez:

   ```bash
   ./scripts/run_all.sh          # fps 2, área útil padrão
   ```

   Isso gera `data/metrics/*.json`, atualiza `AGENTS.md`, `GEMINI.md` e `style.md`.

   Ou rode as etapas separadas:

   ```bash
   python3 scripts/analyze_video.py data/raw/referencia.mp4 --fps 2
   python3 scripts/build_style_md.py data/metrics/ -o style.md
   ```

3. Para inspecionar frames visualmente (não é necessário para as métricas):

   ```bash
   ./scripts/extract_frames.sh data/raw/referencia.mp4 2
   ```

## Estrutura

```text
cinematic-skills/
├── README.md                 # índice e instruções de uso
├── CHANGELOG.md              # histórico de mudanças nas skills e nos dados
├── AGENTS.md                 # gerado: entrada para Codex, OpenCode etc.
├── GEMINI.md                 # gerado: entrada para Gemini CLI
├── style.md                  # gerado: métricas dos vídeos de referência
├── install.sh                # instala no diretório global de cada ferramenta
├── skills/                   # fonte única, Markdown puro e neutro
│   ├── cinematic-lighting/   # SKILL.md + reference.md
│   ├── color-grading/
│   ├── camera-movement/
│   └── prompt-templates/
├── data/
│   ├── raw/                  # vídeos de referência (fora do Git)
│   └── metrics/              # JSON com as métricas de cada vídeo (versionado)
├── scripts/
│   ├── run_all.sh            # pipeline completo
│   ├── analyze_video.py      # métricas de luz, cor e movimento
│   ├── build_style_md.py     # gera style.md a partir de data/metrics/
│   ├── build_entrypoints.py  # gera AGENTS.md e GEMINI.md
│   └── extract_frames.sh     # frames com ffmpeg, para inspeção visual
├── tests/
│   ├── cases.json            # casos de teste: prompt, gênero, skills usadas
│   ├── results/              # um JSON por rodada, com métricas e notas
│   │   └── rodada-01.json
│   └── images/               # imagens geradas, separadas por rodada
│       └── rodada-01/
└── .gitignore
```

## Requisitos

- Python 3.10+ com `opencv-python` e `numpy`:

  ```bash
  pip install opencv-python numpy
  ```

- `ffmpeg`, apenas para `extract_frames.sh`

## Licença

Uso livre para estudo e projetos pessoais. Vídeos de referência em `data/raw/` pertencem aos seus respectivos autores e não são distribuídos neste repositório.
