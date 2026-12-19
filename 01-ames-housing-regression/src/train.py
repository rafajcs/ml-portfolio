"""Orquestração de treino, CV fixa, tuning e ensembling — Nível 1 (`01-ames-housing-regression`).

Responsabilidade
----------------
Executar o treinamento reproduzível usando uma validação cruzada fixa e
compartilhada entre todas as fases, comparando famílias de modelos e persistindo
previsões OOF, métricas por dobra e submissões válidas.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Configuração e seed global de `src/config.py`.
    - Dados brutos/intermediários validados e transformadores de `src/features.py`.
    - Família/fase alvo e parâmetros de rodada (CLI ou config).

Saídas esperadas (em `RUNS_DIR` / `ML_ARTIFACTS_DIR`, gitignorado):
    - Índices fixos da CV (K-Fold estratificado por quantis de $\\ln(1+y)$, 5 ou 10 dobras).
    - Previsões OOF (em $z = \\ln(1+y)$ e invertidas via $e^{\\hat{z}}-1$) e previsões no teste.
    - Métricas por dobra, média, desvio-padrão e tempo de treino.
    - Arquivo de submissão válido no formato oficial do Kaggle (marco zero na Fase 1).

Alinhamento objetivo-métrica
----------------------------
- Minimizar RMSE em $z = \\ln(1+y)$ equivale a minimizar RMSLE em $y$.
- O placar público do Kaggle é apenas sanity check esporádico — nunca guia de tuning.
"""

# TODO: Fase 1 — Gerar e persistir índices fixos da CV estratificada por
#       quantis de log1p(SalePrice).
# TODO: Fase 1 — Orquestrar baseline end-to-end com Ridge em z=log1p(y) e salvar
#       submissão Kaggle válida.
# TODO: Fase 2 — Suportar execução isolada de cada bloco de feature engineering
#       e hipótese controlada de outliers via CV.
# TODO: Fase 3 — Comparar famílias: lineares (Ridge, Lasso, ElasticNet) vs.
#       boosting (LightGBM, XGBoost, CatBoost).
# TODO: Fase 4 — Integrar busca bayesiana com Optuna (espaço enxuto e
#       regularização forte para evitar sobreajuste do CV).
# TODO: Fase 4 — Implementar combinação linear ponderada ou stacking regularizado
#       exclusivamente sobre previsões OOF.
# TODO: Persistir metadados da rodada compatíveis com experiments/experiment_log.md.
