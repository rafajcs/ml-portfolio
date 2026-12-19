# Tabela de Ablação — Nível 3: Speech Commands DSP

Siga [../../docs/ablation_template.md](../../docs/ablation_template.md).
**Métrica principal:** F1-macro (complementada por matriz de confusão e benchmark de inferência).

| Experimento / Fase | Hipótese Testada | Alteração Isolada | F1-macro (Média ± DP) | Tempo de Treino | Delta vs. Baseline | Decisão (Mantida / Rejeitada) e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_dsp_rf` | Baseline DSP clássico | `FFT`/energia + `MFCC` → `RandomForest` | — | — | — (ref.) | — |
| `exp_001_dsp_mlp` | Classificador neural tabular | `FFT`/energia + `MFCC` → `MLP` | — | — | — | — |
| `exp_002_mel_cnn` | Feature learning 2D | Espectrograma Mel 2D → CNN compacta | — | — | — | — |

## Hipóteses Rejeitadas

- `—`
