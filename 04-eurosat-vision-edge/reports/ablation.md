# Tabela de Ablação — Nível 4: EuroSAT Vision & Edge

Siga [../../docs/ablation_template.md](../../docs/ablation_template.md).

| Experimento / Fase | Hipótese Testada | Alteração Isolada | Acurácia / F1-macro (Média ± DP) | ECE (Pré → Pós TS) | Tempo de Treino | Delta vs. Baseline | Decisão (Mantida / Rejeitada) e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_cnn_scratch` | Baseline sem pré-treino | CNN simples do zero | — | — | — | — (ref.) | — |
| `exp_001_mobilenetv3_convnext` | Backbone convolucional eficiente | `MobileNetV3` ou `ConvNeXt` | — | — | — | — | — |
| `exp_002_vit` | Arquitetura baseada em atenção | `ViT` (`timm`/`transformers`) | — | — | — | — | — |

## Hipóteses Rejeitadas

- `—`
