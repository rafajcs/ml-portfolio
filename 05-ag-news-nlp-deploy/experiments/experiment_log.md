# Log de Experimentos — Nível 5: AG News NLP & Deploy

Siga [../../docs/experiment_log_template.md](../../docs/experiment_log_template.md). Checkpoints e adaptadores LoRA ficam em `experiments/runs/` (gitignorado) ou `ML_ARTIFACTS_DIR`.

| Run ID | Data | Commit / Config | Ambiente | Seed | Modelo / Método | F1-macro | Tempo / Época | Memória GPU (VRAM) | Params Treináveis | Artefatos | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `run_000_tfidf_linear` | — | — | Windows CPU | — | `TF-IDF` + `LinearSVM`/`LogReg` | — | — | — (CPU) | — | — | Baseline |
| `run_001_distilbert_full` | — | — | Colab T4 | — | `DistilBERT` (*full*) | — | — | — | — | — | — |
| `run_002_distilbert_lora` | — | — | Colab T4 | — | `DistilBERT` + LoRA | — | — | — | — | — | — |
