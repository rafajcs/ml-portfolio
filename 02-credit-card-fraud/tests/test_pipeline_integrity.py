"""Esqueleto de testes de integridade do pipeline — Nível 2 (`02-credit-card-fraud`).

Contratos a validar (pytest)
----------------------------
- Ausência de `NaN`/`Inf` pós-transformação e nos scores preditos.
- Preservação exata da contagem de linhas e índices na validação/teste (o
  `resampling` nunca deve alterar o tamanho do conjunto de validação/teste).
- Scores finitos compatíveis com cálculo de PR-AUC (inclusive para `IsolationForest`).

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Criar pequenos DataFrames sintéticos em memória (sem CSV real, kaggle.json ou Drive).
# TODO: Testar ausência de NaN/Inf pós-transformação e saída de scores.
# TODO: Testar preservação da contagem de linhas e IDs na etapa de inferência/validação.
# TODO: Testar contrato de conversão do score de anomalia do IsolationForest para ranking.
