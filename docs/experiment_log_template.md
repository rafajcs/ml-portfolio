# Template de Registro de Experimentos

Copie esta estrutura para `<subprojeto>/experiments/experiment_log.md`. Cada entrada representa uma execução reproduzível cujos artefatos pesados ficam em `experiments/runs/<run_id>/` (gitignorado) ou em `ML_ARTIFACTS_DIR` no Google Drive.

## Regras de Registro

- Registrar **toda** rodada que entrar na tabela de ablação (incluindo tentativas rejeitadas).
- Preencher `commit / config` para permitir reprodução exata.
- Manter valores vazios como `—` até execução real.

## Registro de Rodadas

| Run ID | Data | Commit / Config | Ambiente | Seed | Partição CV | Modelo / Hiperparâmetros Principais | Métrica OOF (Média ± DP) | Tempo | Artefatos OOF Gerados | Observações |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `run_000` | — | — | Windows CPU / Colab T4 | — | — | — | — | — | — | — |

## Detalhamento por Rodada (Opcional para Tuning / Runs Críticos)

```text
Run ID: —
Data: —
Commit / Config: —
Ambiente: [Windows CPU | Colab T4]
Seed global: —
Partição CV: —
Comando executado: —
Hiperparâmetros principais: —
Métricas por dobra: —
Métrica OOF agregada: —
Artefatos OOF / modelos (local ou Drive): —
Notas e decisão: —
```
