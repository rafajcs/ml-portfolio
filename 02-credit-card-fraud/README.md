# Nível 2 — Credit Card Fraud Detection (`02-credit-card-fraud`)

> **Status:** Scaffolding pronto. Nenhuma solução implementada e nenhuma métrica preenchida (`—`).

---

## 1. Problema, Domínio e Métrica Alvo

- **Plataforma / Dataset:** Kaggle — *Credit Card Fraud Detection* (~285 mil transações com ~**0,17% de fraudes** — desbalanceamento severo).
- **Tarefa:** Classificação binária altamente desbalanceada / detecção de anomalias.
- **Métrica principal:** **PR-AUC** (*Average Precision / Area Under the Precision-Recall Curve*). **Não usar acurácia global como critério de decisão.**
- **Decisão operacional:** ajuste explícito de limiar (*threshold*) modelando o **trade-off entre falso negativo (fraude não detectada) e falso positivo (bloqueio indevido de cliente legítimo)** conforme matriz de custo de negócio.
- **Ambiente alvo:** Windows nativo (CPU) com `.venv` isolado.

---

## 2. Contrato de Dados e Riscos de Vazamento

Consulte [data/DATA.md](data/DATA.md).

- **Esquema esperado:** `Time`, `V1`–`V28` (componentes PCA já anonimizadas), `Amount`, `Class` (`0` = legítima, `1` = fraude).
- **Divisão estratificada obrigatória** para preservar a taxa de ~0,17% entre dobras/splits.
- **Ordem temporal (risco de vazamento):** verificar se `Time` impõe dependência temporal relevante; comparar ou adotar divisão temporal (evitando vazar transações futuras no treino do passado).
- **`resampling` estritamente in-fold:** qualquer uso de `SMOTE` ou *undersampling* via `imbalanced-learn` deve ocorrer **exclusivamente dentro do treino de cada dobra** (nunca antes do split e nunca na validação/teste). Garantido por contrato em `tests/test_no_leakage.py`.
- **Escala de `Amount` e `Time`:** ajustada estritamente na dobra de treino.

---

## 3. Arquitetura do Pipeline

- **Famílias comparadas (dois paradigmas):**
  1. **Supervisionado:** baseline `LogisticRegression` e `XGBoost` com `scale_pos_weight` (com e sem `resampling` in-fold via `imbalanced-learn`).
  2. **Não supervisionado (detecção de anomalias):** `IsolationForest` avaliado via score de anomalia convertido para ranking / PR-AUC.
- **Módulos em `src/` (apenas contratos/stubs):**
  - `src/config.py` — caminhos (`pathlib.Path`, `PROJECT_ROOT`, override `ML_DATA_DIR`/`ML_ARTIFACTS_DIR`), seed global, split estratificado/temporal e parâmetros de custo FN/FP.
  - `src/data_contract.py` — validação de esquema (`Time`, `V1`–`V28`, `Amount`, `Class`), taxa de classe, nulos e verificação de ordem temporal.
  - `src/features.py` — escala de `Amount`/`Time` e construção de pipelines com `imbalanced-learn` (`SMOTE`/undersampling) aplicados somente no treino da dobra.
  - `src/train.py` — orquestração da validação e comparação `LogisticRegression` vs. `XGBoost` (`scale_pos_weight`) vs. `IsolationForest` com persistência de scores OOF.
  - `src/evaluate.py` — PR-AUC, curva Precision-Recall, seleção de limiar por trade-off FN/FP e insumos de erro.

---

## 4. Tabela de Ablação

Tabela completa em [reports/ablation.md](reports/ablation.md).

| Experimento / Fase | Hipótese Testada | Alteração Isolada | PR-AUC OOF (Média ± DP) | Tempo de Treino | Delta vs. Baseline | Decisão e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_logreg_baseline` | Marco zero supervisionado | `LogisticRegression` + escala in-fold | — | — | — (ref.) | — |
| `exp_001_logreg_smote` | Efeito do `SMOTE` in-fold | `imbalanced-learn` dentro da dobra | — | — | — | — |
| `exp_002_logreg_undersample` | Efeito de undersampling in-fold | `imbalanced-learn` dentro da dobra | — | — | — | — |
| `exp_003_xgboost_weighted` | Árvore com ponderação de classe | `XGBoost` (`scale_pos_weight`) | — | — | — | — |
| `exp_004_isolation_forest` | Detecção de anomalias não supervisionada | `IsolationForest` | — | — | — | — |

---

## 5. Análise de Erros e Limitações de Generalização

Roteiro completo em [reports/error_analysis.md](reports/error_analysis.md).

- **Análise de trade-off FN vs. FP por limiar:** —
- **Erros por faixa de valor (`Amount`) e janela temporal (`Time`):** —
- **Limitações de domínio:** variáveis `V1`–`V28` anonimizadas por PCA impedem interpretabilidade semântica direta; dataset cobre uma janela temporal curta (2 dias) sem garantia de generalização para sazonalidade ou novos padrões de fraude.

---

## 6. Como Reproduzir (Windows PowerShell + `.venv`)

```powershell
Set-Location .\02-credit-card-fraud
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r .\requirements.txt

# Download via Kaggle CLI (ver data/DATA.md)
# kaggle datasets download -d mlg-ulb/creditcardfraud -p .\data\raw

# Testes e execução futura (após implementação)
# python -m pytest tests
# python -m src.train
# python -m src.evaluate
```
