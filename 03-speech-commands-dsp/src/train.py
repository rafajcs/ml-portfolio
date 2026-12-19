"""Orquestração de treino (DSP clássico vs. CNN 2D) — Nível 3 (`03-speech-commands-dsp`).

Responsabilidade
----------------
Treinar e comparar, sobre os mesmos splits disjuntos por `speaker_id`:
    - `RandomForest` ou `MLP` sobre `FFT` / energia por banda + `MFCC`.
    - CNN compacta sobre espectrograma Mel 2D (GPU T4 no Colab quando necessário).

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Configuração de `src/config.py`, features de `src/features.py` e seleção
      de família (`rf`, `mlp`, `mel_cnn`).

Saídas esperadas (em `RUNS_DIR` / `ML_ARTIFACTS_DIR`, gitignorado):
    - Checkpoints / modelo final, probabilidades OOF/validação e tempo de treino.
    - Métricas por split compatíveis com `reports/ablation.md`.
"""

# TODO: Orquestrar baseline DSP clássico (FFT/energia + MFCC -> RandomForest e MLP).
# TODO: Orquestrar treino da CNN compacta sobre espectrograma Mel 2D (suportando GPU T4 via Colab).
# TODO: Propagar seed global e persistir checkpoints e métricas em ML_ARTIFACTS_DIR.
