# Tabela de Ablação — Nível 1: Ames Housing Regression

Siga as regras de [../../docs/ablation_template.md](../../docs/ablation_template.md).

- **CV fixa e compartilhada:** K-Fold estratificado por quantis de $z = \ln(1+y)$ (5 ou 10 dobras — definir na Fase 0/1 e manter em todas as linhas).
- **Regra:** uma única alteração isolada por linha; manter sempre hipóteses rejeitadas documentadas.
- **Alinhamento objetivo-métrica:** RMSE em $z = \ln(1+y)$ equivale a RMSLE em $y$.

| Experimento / Fase | Hipótese Testada | Alteração Isolada | RMSLE OOF (Média ± DP) | Tempo de Treino | Delta vs. Baseline | Decisão (Mantida / Rejeitada) e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `fase_01_baseline_ridge` | Marco zero end-to-end | Pipeline mínimo + `Ridge` sobre $z=\ln(1+y)$ | — | — | — (ref.) | — |
| `fase_02_imputacao_grupo` | Imputação condicional reduz ruído | — | — | — | — | — |
| `fase_02_ordinal_explicito` | Mapeamento ordinal preserva hierarquia | — | — | — | — | — |
| `fase_02_dominio_area_idade` | Atributos compostos (área total real, idade, reforma, banh./quarto, flags) | — | — | — | — | — |
| `fase_02_assimetria` | Transformação controlada de assimetria | — | — | — | — | — |
| `fase_02_target_encoding` | Target encoding suavizado in-fold em alta cardinalidade (opcional) | — | — | — | — | — |
| `fase_02_politica_outliers` | Teste controlado de tratamento/remoção de outliers via CV | — | — | — | — | — |
| `fase_03_linear_lasso` | Esparsidade L1 no ramo linear | `Lasso` | — | — | — | — |
| `fase_03_linear_elasticnet` | Regularização L1+L2 no ramo linear | `ElasticNet` | — | — | — | — |
| `fase_03_gbdt_lightgbm` | Viés não linear de árvores (ramo árvores) | `LightGBM` | — | — | — | — |
| `fase_03_gbdt_xgboost` | Viés não linear de árvores (ramo árvores) | `XGBoost` | — | — | — | — |
| `fase_03_gbdt_catboost` | Tratamento nativo de categóricas (ramo árvores) | `CatBoost` | — | — | — | — |
| `fase_04_optuna_tuning` | Busca bayesiana enxuta e regularizada | `Optuna` | — | — | — | — |
| `fase_04_ensemble_oof` | Diversidade de resíduos OOF | Combinação linear / stacking regularizado sobre OOF | — | — | — | — |

## Registro de Hipóteses Rejeitadas

- `—`
