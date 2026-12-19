# Tabela de Ablação — Nível 5: AG News NLP & Deploy

Siga [../../docs/ablation_template.md](../../docs/ablation_template.md).
**Métricas obrigatórias:** F1-macro, tempo por época, consumo de memória de GPU (VRAM) e contagem de parâmetros treináveis.

| Experimento / Fase | Hipótese Testada | Alteração Isolada | F1-macro | Tempo / Época | Memória GPU (VRAM) | Parâmetros Treináveis | Delta vs. Baseline | Decisão (Mantida / Rejeitada) e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_tfidf_linear` | Baseline linear forte justifica ou não custo de Transformer | `TF-IDF` + `LinearSVM` ou `LogisticRegression` | — | — | — (CPU) | — | — (ref.) | — |
| `exp_001_distilbert_full` | Ganho de representação contextual | `DistilBERT` (*full fine-tuning*) | — | — | — | — | — | — |
| `exp_002_distilbert_lora` | Eficiência de memória e parâmetros | `DistilBERT` + **LoRA (`peft`)** | — | — | — | — | — | — |

## Hipóteses Rejeitadas

- `—`
