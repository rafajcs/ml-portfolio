# Template de Tabela de Ablação

Copie esta estrutura para `<subprojeto>/reports/ablation.md` e adapte as colunas apenas quando a modalidade exigir métricas extras (ex.: latência CPU no Nível 3, ECE no Nível 4, VRAM/parâmetros treináveis no Nível 5).

## Regras de Preenchimento

- **Uma alteração isolada por linha:** não misturar várias hipóteses no mesmo experimento.
- **CV idêntica:** todos os números devem ser medidos exatamente sobre a mesma partição de dobras.
- **Sem números fictícios:** use `—` até que o experimento seja efetivamente executado e registrado em `experiments/experiment_log.md`.
- **Registrar hipóteses rejeitadas:** experimentos que pioraram a métrica ou empataram com maior complexidade devem permanecer na tabela com `Rejeitada` e justificativa clara.

## Tabela Comparativa

| Experimento / Fase | Hipótese Testada | Alteração Isolada | Métrica OOF (Média ± DP) | Tempo de Treino | Delta vs. Baseline | Decisão (Mantida / Rejeitada) e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_baseline` | Marco zero end-to-end | Pipeline mínimo + modelo baseline | — | — | — (ref.) | — |
| `exp_001` | — | — | — | — | — | — |
| `exp_002` | — | — | — | — | — | — |
| `exp_003` | — | — | — | — | — | — |

## Resumo de Hipóteses Rejeitadas

- `—` (listar explicitamente o que foi descartado e o porquê, evitando retrabalho futuro).
