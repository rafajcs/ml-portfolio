"""Orquestração de treino (TF-IDF vs. DistilBERT full vs. LoRA) — Nível 5 (`05-ag-news-nlp-deploy`).

Responsabilidade
----------------
Treinar e comparar, sobre a mesma partição de avaliação:
    1. Baseline linear forte (`TF-IDF` + `LinearSVM` ou `LogisticRegression`).
    2. `DistilBERT` (*full fine-tuning*) na GPU T4 do Colab.
    3. `DistilBERT` + **LoRA (`peft`)** na GPU T4 do Colab.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Configuração de `src/config.py` e método alvo (`tfidf_linear`,
      `distilbert_full`, `distilbert_lora`).

Saídas esperadas (em `RUNS_DIR` / `ML_ARTIFACTS_DIR`, gitignorado):
    - Checkpoints / adaptadores LoRA e logits/previsões de validação e teste.
    - Métricas obrigatórias para `reports/ablation.md`: **F1-macro**, **tempo
      por época**, **consumo de memória de GPU (VRAM)** e **contagem de
      parâmetros treináveis**.
"""

# TODO: Orquestrar baseline linear forte (TF-IDF + LinearSVM ou LogisticRegression) em CPU.
# TODO: Orquestrar full fine-tuning de DistilBERT (GPU T4 no Colab) medindo
#       tempo/época e pico de VRAM.
# TODO: Orquestrar fine-tuning eficiente com LoRA (peft) registrando contagem
#       de parâmetros treináveis.
# TODO: Persistir checkpoints/adaptadores e previsões em ML_ARTIFACTS_DIR.
