# Nível 1 — Ames Housing Regression (`01-ames-housing-regression`)

> **Status:** Scaffolding pronto — **foco prioritário para iniciar a Fase 0** (execução local em CPU no Windows).
> Nenhuma solução implementada e nenhuma métrica preenchida (`—`).

---

## 1. Problema, Domínio e Métrica Alvo

- **Plataforma / Dataset:** Kaggle — *House Prices – Advanced Regression Techniques* (~1.460 imóveis de treino, ~1.459 de teste, ~79 atributos heterogêneos; Ames, Iowa, vendas entre **2006 e 2010**).
- **Tarefa:** Regressão tabular supervisionada do preço de venda (`SalePrice`).
- **Métrica alvo:** **RMSLE** (*Root Mean Squared Logarithmic Error*).
- **Alinhamento objetivo-métrica:**
  - Minimizar RMSE sobre o alvo transformado $z = \ln(1 + y)$ equivale matematicamente a minimizar RMSLE sobre $y$.
  - A inversão $\hat{y} = e^{\hat{z}} - 1$ aproxima a **mediana condicional** (adequada para RMSLE) sob a hipótese estatística de que $\ln(1 + Y) \mid X$ tem distribuição próxima de simétrica. Se os resíduos em log mostrarem assimetria relevante, esse desvio deve ser verificado e registrado na análise de erro (**Fases 1 e 5**). Além disso, caso a métrica de negócio fosse RMSE em dólares, essa inversão teria viés sistemático para baixo (subestimando a média condicional) e exigiria correção específica.
- **Ambiente alvo:** Windows nativo (CPU) com `.venv` isolado. Backup opcional de artefatos no Google Drive.

---

## 2. Contrato de Dados e Riscos de Vazamento

Consulte [data/DATA.md](data/DATA.md) e o template de auditoria [reports/fase_00_eda_contrato/eda_contrato_template.md](reports/fase_00_eda_contrato/eda_contrato_template.md).

- **Taxonomia semântica obrigatória (Fase 0):** classificar integralmente as ~79 colunas segundo o dicionário oficial (`data_description.txt`): numéricas contínuas, discretas / códigos disfarçados (ex.: `MSSubClass`), ordinais com hierarquia fixa e nominais.
- **Nulos estruturais vs. faltantes reais:** distinguir `NA` que significa "ausência de característica" (ex.: sem garagem, sem porão, sem piscina) de valores efetivamente ausentes.
- **Categorias exclusivas no teste e drift:** mapear níveis presentes apenas no teste e checar deslocamento de distribuição entre treino e teste.
- **Riscos de vazamento controlados:**
  - Toda imputação (incluindo imputação condicional por grupo), escala, transformação de assimetria, codificação categórica, `target encoding` (se testado em alta cardinalidade como `Neighborhood`) e seleção de atributos devem ocorrer **estritamente dentro da dobra de treino**, com suavização/regularização quando aplicável.
- **Política de outliers:** **nunca** excluir registros manualmente "no olho". Qualquer remoção ou tratamento de outliers deve ser testado como hipótese controlada via CV e documentado mesmo se rejeitado.

---

## 3. Arquitetura do Pipeline (6 Fases Incrementais)

Todas as fases compartilham **a mesma validação cruzada fixa**: K-Fold estratificado por quantis de $\ln(1 + y)$ (**5 ou 10 dobras**), salvando índices de dobra ou previsões OOF em `experiments/runs/` (gitignorado).

| Fase | Escopo | Diretórios Relacionados |
| :--- | :--- | :--- |
| **Fase 0** — `fase_00_eda_contrato` | Leitura integral do dicionário oficial; classificação semântica; nulos estruturais vs. reais; assimetria, colinearidade Pearson/Spearman; categorias exclusivas no teste. | `notebooks/fase_00_eda_contrato/`, `reports/fase_00_eda_contrato/` |
| **Fase 1** — `fase_01_baseline_end_to_end` | Tubulação completa mínima + modelo linear regularizado (`Ridge`) sobre $z = \ln(1+y)$ + geração de submissão válida no Kaggle como marco zero. | `notebooks/fase_01_baseline_end_to_end/`, `reports/fase_01_baseline_end_to_end/` |
| **Fase 2** — `fase_02_feature_engineering` | Imputação condicional por grupo fisicamente justificável; mapeamento ordinal explícito; atributos compostos (área total real, idade na venda, tempo desde reforma, proporção banheiro/quarto, flags de presença); teste controlado de assimetria — cada bloco medido isoladamente na ablação. | `notebooks/fase_02_feature_engineering/`, `reports/fase_02_feature_engineering/` |
| **Fase 3** — `fase_03_model_families` | Comparação de vieses indutivos distintos: lineares (`Ridge`, `Lasso`, `ElasticNet`) vs. boosting de árvores (`LightGBM`, `XGBoost`, `CatBoost`). Separar ramo linear (escala/assimetria) do ramo de árvores, compartilhando limpeza semântica e CV fixa. | `notebooks/fase_03_model_families/`, `reports/fase_03_model_families/` |
| **Fase 4** — `fase_04_tuning_ensembling` | Busca bayesiana (`Optuna`) com espaço enxuto e regularização forte para evitar sobreajuste do CV; avaliação da **correlação dos resíduos OOF** (não das previsões); combinação linear ponderada ou stacking regularizado exclusivamente sobre OOF; placar público do Kaggle apenas como *sanity check* esporádico. | `notebooks/fase_04_tuning_ensembling/`, `reports/fase_04_tuning_ensembling/` |
| **Fase 5** — `fase_05_auditoria_shap` | Explicabilidade global e local com `SHAP`; inspeção manual dos 10 piores resíduos absolutos e relativos; erro estratificado por bairro (`Neighborhood`), condição de venda (`SaleCondition`) e faixa de preço; limitações temporais e geográficas. | `notebooks/fase_05_auditoria_shap/`, `reports/fase_05_auditoria_shap/` |

### Módulos em `src/` (apenas contratos/stubs)

- `src/config.py` — caminhos (`pathlib.Path`, `PROJECT_ROOT`, override `ML_DATA_DIR`/`ML_ARTIFACTS_DIR`), seed global, definição da CV e metadados semânticos.
- `src/data_contract.py` — esquema esperado, tipos, faixas válidas, nulos estruturais e drift treino vs. teste.
- `src/features.py` — transformações compatíveis com pipeline, ajustadas apenas no treino da dobra, com ramos separados (linear vs. árvores).
- `src/train.py` — orquestração da CV fixa, comparação entre famílias, tuning/ensembling OOF e persistência de previsões OOF e métricas por dobra.
- `src/evaluate.py` — RMSLE/RMSE em log, correlação de resíduos OOF e insumos para análise de erro/SHAP.

---

## 4. Tabela de Ablação

Tabela completa em [reports/ablation.md](reports/ablation.md). Nenhuma célula possui resultado ainda (`—`).

| Experimento / Fase | Hipótese Testada | Alteração Isolada | RMSLE OOF (Média ± DP) | Tempo de Treino | Delta vs. Baseline | Decisão e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `fase_01_ridge_baseline` | Marco zero end-to-end | Pipeline mínimo + `Ridge` em $z=\ln(1+y)$ | — | — | — (ref.) | — |
| `fase_02_bloco_imputacao` | Imputação condicional por grupo | — | — | — | — | — |
| `fase_02_bloco_ordinal` | Mapeamento ordinal explícito | — | — | — | — | — |
| `fase_02_bloco_dominio` | Atributos compostos imobiliários | — | — | — | — | — |
| `fase_02_bloco_assimetria` | Transformação de assimetria | — | — | — | — | — |
| `fase_02_outliers_check` | Hipótese controlada de outliers | — | — | — | — | — |
| `fase_03_familias_modelos` | Lineares vs. boosting | — | — | — | — | — |
| `fase_04_tuning_ensemble` | `Optuna` + ensemble sobre OOF | — | — | — | — | — |

---

## 5. Análise de Erros e Limitações de Generalização

Roteiro completo em [reports/error_analysis.md](reports/error_analysis.md).

- **SHAP (global e local):** —
- **10 piores resíduos absolutos e 10 piores relativos:** —
- **Erro estratificado (`Neighborhood`, `SaleCondition`, faixa de preço):** —
- **Limitações temporais e geográficas:** dados restritos a vendas de Ames/Iowa entre 2006 e 2010 (período que inclui a crise imobiliária de 2008), sem garantia de extrapolação direta para outros mercados ou regimes inflacionários.

---

## 6. Como Reproduzir (Windows PowerShell + `.venv`)

```powershell
# 1. Entrar no subprojeto e criar/ativar ambiente isolado
Set-Location .\01-ames-housing-regression
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar dependências após revisar requirements.txt
python -m pip install --upgrade pip
pip install -r .\requirements.txt

# 3. Baixar os dados via Kaggle CLI (ver instruções em data/DATA.md)
# kaggle competitions download -c house-prices-advanced-regression-techniques -p .\data\raw

# 4. Executar testes de contrato isolados no subprojeto (quando implementados)
python -m pytest tests

# 5. Fluxo futuro de execução dos scripts de src/ (após implementação)
# python -m src.train
# python -m src.evaluate
```

> **Colab / Backup:** este projeto é leve e roda integralmente em CPU local no Windows. Caso deseje backup de `experiments/runs/` ou submissões, consulte [../docs/colab_and_backup_workflow.md](../docs/colab_and_backup_workflow.md).
