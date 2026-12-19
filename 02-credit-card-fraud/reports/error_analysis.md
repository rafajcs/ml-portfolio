# Análise de Erros — Nível 2: Credit Card Fraud Detection

Baseado em [../../docs/error_analysis_template.md](../../docs/error_analysis_template.md).

## 1. Resumo Quantitativo OOF

- **Modelo / Run ID:** —
- **PR-AUC OOF (Média ± DP):** —
- **Limiar selecionado e critério de custo (FN vs. FP):** —

## 2. Trade-off de Limiar (*Threshold*)

| Limiar | Precision | Recall | F1 (classe fraude) | Falsos Negativos (FN) | Falsos Positivos (FP) | Custo Total Estimado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| — | — | — | — | — | — | — |

## 3. Estratificação por Valor (`Amount`) e Janela Temporal (`Time`)

| Dimensão / Subgrupo | N Transações | N Fraudes | FN | FP | Observações |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Amount` baixo | — | — | — | — | — |
| `Amount` médio | — | — | — | — | — |
| `Amount` alto | — | — | — | — | — |
| `Time` (janela inicial / final) | — | — | — | — | — |

## 4. Limitações de Domínio e Generalização

- Anonimização PCA (`V1`–`V28`) limita explicabilidade de negócio.
- Janela temporal curta (verificar risco de drift e ordem temporal em `Time`).
- Custos reais de FN e FP dependem da política de risco do emissor/adquirente.
