# Log de Experimentos — Nível 1: Ames Housing Regression

Siga as regras de [../../docs/experiment_log_template.md](../../docs/experiment_log_template.md).
Artefatos pesados (previsões OOF, índices de dobra, modelos, submissões) ficam em `experiments/runs/<run_id>/` (gitignorado) ou em `ML_ARTIFACTS_DIR` no Google Drive.

## Registro de Rodadas

| Run ID | Data | Commit / Config | Ambiente | Seed | Partição CV | Modelo / Hiperparâmetros Principais | RMSLE OOF (Média ± DP) | Tempo | Artefatos OOF Gerados | Observações |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `run_000_baseline` | — | — | Windows CPU | — | — | `Ridge` em $z=\ln(1+y)$ | — | — | — | Marco zero (Fase 1) |
| `run_001` | — | — | Windows CPU | — | — | — | — | — | — | — |
