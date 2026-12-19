"""Orquestração de treino e comparação de paradigmas — Nível 2 (`02-credit-card-fraud`).

Responsabilidade
----------------
Treinar e comparar, sobre a mesma partição de validação estratificada (e com
verificação temporal opcional), modelos supervisionados e detecção de anomalias
não supervisionada, persistindo scores OOF e métricas por dobra.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Configuração de `src/config.py` e pipelines de `src/features.py`.
    - Família alvo (`logistic_regression`, `xgboost`, `isolation_forest`).

Saídas esperadas (em `RUNS_DIR` / `ML_ARTIFACTS_DIR`, gitignorado):
    - Scores contínuos OOF por dobra (para cálculo de PR-AUC e ajuste de limiar).
    - Métricas PR-AUC por dobra, média, desvio-padrão e tempo de treino.
    - Registro estruturado compatível com `experiments/experiment_log.md`.
"""

# TODO: Implementar split estratificado fixo (e opção de validação temporal em Time).
# TODO: Orquestrar baseline supervisionado (LogisticRegression) com e sem resampling in-fold.
# TODO: Orquestrar XGBoost com scale_pos_weight calculado estritamente no treino da dobra.
# TODO: Orquestrar detecção de anomalias não supervisionada (IsolationForest).
# TODO: Persistir scores OOF e metadados de execução sem usar acurácia global como critério.
