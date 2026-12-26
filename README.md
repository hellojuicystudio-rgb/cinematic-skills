# Cinematic Skills

Skills de cinematografia para agentes de IA: iluminação, color grading, movimento de câmera e templates de prompt, com scripts para extrair métricas de vídeos de referência e transformar esses números em um guia de estilo (`style.md`).

O conteúdo é **Markdown puro e neutro** — sem recursos exclusivos de nenhuma ferramenta. Uma fonte (`skills/`), vários formatos de entrada:

| Ferramenta | Arquivo de entrada |
|---|---|
| Claude e outras com suporte a skills | `skills/*/SKILL.md` |
| Codex, OpenCode e outras que leem AGENTS.md | `AGENTS.md` (gerado) |
| Gemini CLI | `GEMINI.md` (gerado) |
| Qualquer chat | Este README é o índice — abra a skill e cole o conteúdo |

`AGENTS.md` e `GEMINI.md` são gerados a partir de `skills/`:

```bash
python3 scripts/build_entrypoints.py
```

Para usar fora do projeto, na localização global de cada ferramenta:

```bash
./install.sh            # detecta as ferramentas instaladas
./install.sh claude     # ou: codex | gemini | opencode
```

## Estrutura

```text
cinematic-skills/
├── README.md                 # índice: todas as skills e quando usar
├── AGENTS.md                 # gerado: entrada p/ Codex, OpenCode etc.
├── GEMINI.md                 # gerado: entrada p/ Gemini CLI
├── install.sh                # instala no diretório global de cada ferramenta
├── skills/                   # fonte única, Markdown puro e neutro
│   ├── cinematic-lighting/
│   │   ├── SKILL.md          # instruções que o agente lê
│   │   └── reference.md      # tabelas e valores detalhados
│   ├── color-grading/
│   │   └── SKILL.md
│   ├── camera-movement/
│   │   └── SKILL.md
│   └── prompt-templates/
│       └── SKILL.md
├── data/
│   ├── raw/                  # MP4s de referência (ou links, se forem grandes)
│   └── metrics/              # saída dos scripts (JSON/CSV)
├── scripts/
│   ├── extract_frames.sh     # ffmpeg: frames a N fps
│   ├── analyze_video.py      # luminância, saturação, fluxo óptico
│   ├── build_style_md.py     # gera o style.md a partir dos JSON
│   └── build_entrypoints.py  # gera AGENTS.md e GEMINI.md de skills/
└── .gitignore                # ignora data/raw se for pesado
```

## Skills — quando usar cada uma

| Skill | Quando usar |
|---|---|
| [cinematic-lighting](skills/cinematic-lighting/SKILL.md) | Descrever/analisar luz de uma cena: esquemas, ratios, temperatura de cor, direção e qualidade. Tabelas em [reference.md](skills/cinematic-lighting/reference.md), lido sob demanda |
| [color-grading](skills/color-grading/SKILL.md) | Definir o tratamento de cor: paletas, contraste, saturação, curvas, skin tones e looks por gênero |
| [camera-movement](skills/camera-movement/SKILL.md) | Planejar câmera: movimentos, lentes, enquadramento e ritmo de corte |
| [prompt-templates](skills/prompt-templates/SKILL.md) | Montar prompts de imagem/vídeo combinando iluminação, grade e câmera |

## Fluxo de trabalho

1. Coloque vídeos de referência em `data/raw/` (arquivos grandes ficam fora do Git — veja `.gitignore`; nesse caso, deixe um `.txt` com o link).
2. Extraia frames:

   ```bash
   ./scripts/extract_frames.sh data/raw/referencia.mp4 2
   ```

3. Analise luminância, saturação e fluxo óptico:

   ```bash
   python3 scripts/analyze_video.py data/raw/referencia.mp4
   ```

   A saída vai para `data/metrics/referencia.json`.

4. Gere o guia de estilo a partir das métricas:

   ```bash
   python3 scripts/build_style_md.py data/metrics/ -o style.md
   ```

## Requisitos

- `ffmpeg` (para `extract_frames.sh`)
- Python 3.10+ com `opencv-python` e `numpy` (para `analyze_video.py`)

```bash
pip install opencv-python numpy
```

## Licença

Uso livre para estudo e projetos pessoais. Vídeos de referência em `data/raw/` pertencem aos seus respectivos autores e não são distribuídos neste repositório.
