# Comparação: colorfulness (Hasler-Süsstrunk) × saturação HSV

Os 17 vídeos de referência medidos com a mesma área útil e taxa de amostragem (2 fps).
Os JSON estão em `data/metrics-v2/`; os JSON antigos em `data/metrics/` não foram alterados
(os campos de saturação, luminância e movimento são idênticos nas duas pastas).

**Correlação de Pearson entre as duas métricas: 0.85.**

| Vídeo | Colorfulness | Rank | Saturação HSV | Rank | Luminância |
|---|---|---|---|---|---|
| 1000015596.mp4 | 100.6 | 1 | 0.714 | 3 | 0.202 |
| 1000015623.mp4 | 96.2 | 2 | 0.708 | 4 | 0.483 |
| 1000015622.mp4 | 87.8 | 3 | 0.643 | 7 | 0.384 |
| 1000015597.mp4 | 83.6 | 4 | 0.810 | 1 | 0.327 |
| 1000015608.mp4 | 69.8 | 5 | 0.652 | 6 | 0.332 |
| 1000015598.mp4 | 67.2 | 6 | 0.600 | 8 | 0.266 |
| 1000015619.mp4 | 58.8 | 7 | 0.809 | 2 | 0.167 |
| 1000015599.mp4 | 55.0 | 8 | 0.693 | 5 | 0.209 |
| 1000015616.mp4 | 54.0 | 9 | 0.460 | 10 | 0.183 |
| 1000015604.mp4 | 45.7 | 10 | 0.489 | 9 | 0.316 |
| 1000015618.mp4 | 33.7 | 11 | 0.299 | 16 | 0.222 |
| 1000015621.mp4 | 31.6 | 12 | 0.430 | 11 | 0.370 |
| 1000015605.mp4 | 31.3 | 13 | 0.418 | 12 | 0.125 |
| 1000015620.mp4 | 30.9 | 14 | 0.374 | 14 | 0.287 |
| 1000015607.mp4 | 30.1 | 15 | 0.328 | 15 | 0.191 |
| 1000015606.mp4 | 19.0 | 16 | 0.401 | 13 | 0.166 |
| 1000015624.mp4 | 13.0 | 17 | 0.156 | 17 | 0.568 |

## Leitura

- **Concordam no geral.** Os vídeos mais e menos coloridos são os mesmos nas duas métricas.
- **Saturação alta em poucas cores** pontua menos em colorfulness. O 1000015619 é o 2º em saturação HSV (0,809) mas cai para o 7º em colorfulness; o 1000015597 é o 1º em saturação HSV (0,810) e cai para o 4º. Nos dois casos a cor é forte, porém concentrada.
- **Variedade de cores** pontua mais em colorfulness. O 1000015622 sobe do 7º lugar em saturação HSV (0,643) para o 3º em colorfulness: a cena tem mais matizes distintos do que a média de saturação indica.
- **Menor distância:** o 1000015624 (tom quase neutro, sat. 0,156) é o mais baixo nas duas métricas.

## Limitações

- Os 17 vídeos são capturas de tela de um app; a interface foi reduzida pela área útil, mas não eliminada totalmente.
- A correlação foi calculada sobre 17 pontos. Serve como indicação, não como prova estatística.
- As faixas de referência em `style.md` ainda não foram recalculadas com colorfulness. Isso é um passo separado.
