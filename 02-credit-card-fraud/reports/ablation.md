# Tabela de Ablação — Nível 2: Credit Card Fraud Detection

Siga [../../docs/ablation_template.md](../../docs/ablation_template.md).
**Métrica principal:** PR-AUC (acurácia global não deve ser usada como critério).

| Experimento / Fase | Hipótese Testada | Alteração Isolada | PR-AUC OOF (Média ± DP) | Tempo de Treino | Delta vs. Baseline | Decisão (Mantida / Rejeitada) e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_logreg_baseline` | Baseline linear supervisionado | `LogisticRegression` + escala in-fold | — | — | — (ref.) | — |
| `exp_001_logreg_smote` | Oversampling sintético in-fold | `SMOTE` (`imbalanced-learn`) dentro da dobra | — | — | — | — |
| `exp_002_logreg_undersample` | Undersampling controlado in-fold | Undersampling dentro da dobra | — | — | — | — |
| `exp_003_xgboost_spw` | Boosting ponderado | `XGBoost` com `scale_pos_weight` | — | — | — | — |
| `exp_004_isolation_forest` | Detecção de anomalias não supervisionada | `IsolationForest` | — | — | — | — |
| `exp_005_split_temporal_check` | Sensibilidade à ordem temporal (`Time`) | Comparação split estratificado vs. temporal | — | — | — | — |

## Hipóteses Rejeitadas

- `—`
