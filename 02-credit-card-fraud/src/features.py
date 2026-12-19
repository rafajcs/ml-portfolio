"""Pré-processamento e resampling in-fold — Nível 2 (`02-credit-card-fraud`).

Responsabilidade
----------------
Construir pipelines compatíveis com `imbalanced-learn`/`scikit-learn` garantindo
que escalas (`Amount`, `Time`) e técnicas de `resampling` (`SMOTE`/undersampling)
sejam ajustadas e aplicadas **estritamente dentro da dobra de treino**.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Dados tabulares validados por `src/data_contract.py`.
    - Estratégia de balanceamento (`none`, `smote`, `undersample`, `class_weight`).

Saídas esperadas (a implementar):
    - Pipeline pronto para `fit`/`predict_proba` (ou `score_samples` no caso de
      `IsolationForest`) sem gerar `NaN`/`Inf` e sem alterar o conjunto de
      validação/teste durante `resampling`.
"""

# TODO: Construir scaler robusto/padrão para Amount e Time (fit estritamente no treino da dobra).
# TODO: Encapsular SMOTE e undersampling via imbalanced-learn Pipeline (nunca antes do split).
# TODO: Garantir ramo sem resampling para XGBoost (scale_pos_weight) e IsolationForest.
