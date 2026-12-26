# Referências externas

Fontes consultadas para evoluir as métricas deste repositório, o que foi
aproveitado de cada uma e o que foi descartado — e por quê. Nenhum código de
terceiros foi copiado; ideias foram reimplementadas do zero a partir da
descrição pública do método.

## Hasler & Süsstrunk (2003) — colorfulness

- **Fonte**: D. Hasler e S. E. Süsstrunk, "Measuring Colorfulness in Natural
  Images", *Proc. SPIE 5007, Human Vision and Electronic Imaging VIII* (2003).
  Descrição matemática pública do método.
- **Licença**: artigo científico; a fórmula é um método publicado, sem código
  associado copiado. Implementação escrita do zero em
  `scripts/analyze_video.py` (`colorfulness_hs`).
- **Aproveitado**: a métrica em si — canais oponentes rg = R−G e
  yb = ½(R+G)−B, combinando dispersão e média:
  C = √(σ_rg² + σ_yb²) + 0,3·√(μ_rg² + μ_yb²). Virou a métrica principal de
  cor (`color.colorfulness_hs`, escala 0–255), porque enxerga a variedade de
  cores da cena, não só o afastamento médio do cinza como a saturação HSV.
- **Descartado**: nada do método; a saturação média HSV foi mantida como campo
  separado (`color.saturation`) para os JSON antigos de `data/metrics/`
  continuarem comparáveis. As faixas de referência de `style.md` e
  `tests/results/` não foram recalibradas — trabalho separado.

## isaacrowntree/color-grade-ai — ciclo fechado de correção

- **Fonte**: https://github.com/isaacrowntree/color-grade-ai — análise apenas
  do `SKILL.md` público via web (dez/2026), sem baixar nem copiar código.
- **Licença**: MIT (declarada no repositório). Mesmo assim, nenhum trecho foi
  copiado: só a ideia foi registrada aqui.
- **O que o projeto faz**: gera LUTs `.cube` de correção para DaVinci Resolve
  e Premiere. O núcleo é um **ciclo fechado de medição**: mede o frame
  (histograma de luminância, balanço de branco por Shades of Gray/White
  Patch, skin tones), propõe uma correção candidata, **aplica a candidata,
  re-mede** e ajusta até a medição bater no alvo (ex.: mediana de luminância
  ~0,45, ganhos RGB perto de 1,0). Também detecta log vs. display-referred,
  casa o grade de um plano com outro (match) e assume Rec.709
  display-referred em todos os alvos.
- **Aproveitado (como ideia, para o futuro)**:
  - O princípio **medir → corrigir → re-medir** como validação: hoje este
    repo só mede referências e gera prompts; um próximo passo natural é
    medir a imagem gerada nos testes (`tests/results/`) contra as métricas
    da referência e iterar o prompt até aproximar — o mesmo ciclo, aplicado
    a prompt em vez de LUT.
  - Alvos numéricos explícitos por métrica (mediana, ganhos) como forma de
    transformar "parece certo" em critério verificável — conversa direta com
    as faixas de `style.md` e as notas de `tests/results/`.
  - A separação medição (Python/NumPy, ciência de cor clássica, sem ML) de
    geração do artefato — mesma filosofia dos scripts daqui.
- **Descartado, e por quê**:
  - Geração de LUT `.cube`, presets e cadeia de nós: fora do escopo — este
    repo mede referências e orienta geração de imagem/vídeo, não corrige
    footage em editor.
  - Detecção log vs. display e alvos Rec.709: os vídeos de referência daqui
    são material já finalizado/capturas; assumir display-referred é
    suficiente e documentar a premissa vale mais que detectar.
  - Balanço de branco automático (Shades of Gray) e correção de skin tone:
    são correções, não medição de estilo; a temperatura aqui já é registrada
    como `warmth_r_minus_b` sem tentar neutralizá-la.
  - Preview interativo no navegador e manifestos de plugin de uma ferramenta
    específica: as skills daqui são Markdown neutro, sem recurso exclusivo.
