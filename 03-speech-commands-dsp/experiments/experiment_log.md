# Log de Experimentos — Nível 3: Speech Commands DSP

Siga [../../docs/experiment_log_template.md](../../docs/experiment_log_template.md). Checkpoints e artefatos exportados ficam em `experiments/runs/` (gitignorado) ou `ML_ARTIFACTS_DIR` no Google Drive.

| Run ID | Data | Commit / Config | Ambiente | Seed | Split (`speaker_id`) | Abordagem / Modelo | F1-macro | Tempo | Artefatos | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `run_000_dsp_rf` | — | — | Windows CPU | — | — | FFT/MFCC + `RandomForest` | — | — | — | Baseline |
| `run_001_mel_cnn` | — | — | Colab T4 | — | — | Mel 2D + CNN compacta | — | — | — | — |
