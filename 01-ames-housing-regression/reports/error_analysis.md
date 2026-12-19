# Análise de Erros e Auditoria SHAP — Nível 1: Ames Housing Regression (Fase 5)

Baseado em [../../docs/error_analysis_template.md](../../docs/error_analysis_template.md). Preencher somente após a conclusão das previsões OOF finais.

---

## 1. Resumo Quantitativo OOF

- **Modelo / ensemble auditado:** —
- **Run ID / Commit:** —
- **Partição CV:** —
- **RMSLE OOF (Média ± DP):** —
- **Inversão usada na avaliação em dólares (sanity check):** $\hat{y} = e^{\hat{z}} - 1$ (aproxima a mediana condicional quando $\ln(1+Y) \mid X$ é aproximadamente simétrica; observar viés em relação ao RMSE em USD).
- **Assimetria dos resíduos em log (verificar nas Fases 1 e 5):** — (se houver assimetria relevante, registrar o desvio na aproximação da mediana condicional).

## 2. Explicabilidade Global e Local (`SHAP`)

- **Principais drivers globais:** —
- **Interações relevantes:** —
- **Casos locais auditados:** —

## 3. Top 10 Piores Resíduos Absolutos (em dólares)

| Rank | `Id` | Dobra | `SalePrice` Real | Previsão ($\hat{y}$) | Resíduo Absoluto | Resíduo em Log | Bairro / Condição de Venda / Notas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | — | — | — | — | — | — | — |
| 2 | — | — | — | — | — | — | — |
| 3 | — | — | — | — | — | — | — |
| 4 | — | — | — | — | — | — | — |
| 5 | — | — | — | — | — | — | — |
| 6 | — | — | — | — | — | — | — |
| 7 | — | — | — | — | — | — | — |
| 8 | — | — | — | — | — | — | — |
| 9 | — | — | — | — | — | — | — |
| 10 | — | — | — | — | — | — | — |

## 4. Top 10 Piores Resíduos Relativos / Em Log

| Rank | `Id` | Dobra | `SalePrice` Real | Previsão ($\hat{y}$) | Erro Relativo (%) | Resíduo em Log | Bairro / Condição de Venda / Notas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | — | — | — | — | — | — | — |
| 2 | — | — | — | — | — | — | — |
| 3 | — | — | — | — | — | — | — |
| 4 | — | — | — | — | — | — | — |
| 5 | — | — | — | — | — | — | — |
| 6 | — | — | — | — | — | — | — |
| 7 | — | — | — | — | — | — | — |
| 8 | — | — | — | — | — | — | — |
| 9 | — | — | — | — | — | — | — |
| 10 | — | — | — | — | — | — | — |

## 5. Estratificação de Erro

### Por Bairro (`Neighborhood`)
| Subgrupo | N | RMSLE | Viés Médio (log) | Observações |
| :--- | :--- | :--- | :--- | :--- |
| — | — | — | — | — |

### Por Condição de Venda (`SaleCondition`)
| Subgrupo | N | RMSLE | Viés Médio (log) | Observações |
| :--- | :--- | :--- | :--- | :--- |
| — | — | — | — | — |

### Por Faixa de Preço
| Faixa | N | RMSLE | Viés Médio (log) | Observações |
| :--- | :--- | :--- | :--- | :--- |
| Baixa | — | — | — | — |
| Intermediária | — | — | — | — |
| Alta / Cauda superior | — | — | — | — |

## 6. Limitações de Generalização (Temporal e Geográfica)

- **Janela temporal (2006–2010):** —
- **Cobertura geográfica (Ames, Iowa):** —
- **Atributos não observados no dataset:** —

## 7. Hipóteses Derivadas

- `—`
