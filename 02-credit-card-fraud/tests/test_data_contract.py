"""Esqueleto de testes de contrato de dados — Nível 2 (`02-credit-card-fraud`).

Contratos a validar (pytest)
----------------------------
- Presença de `Time`, `V1`–`V28`, `Amount` e `Class` com tipos numéricos.
- `Class` restrito a `{0, 1}` e `Amount >= 0`, `Time >= 0`.
- Ausência de `NaN`/`Inf` nas colunas obrigatórias.
- Alerta caso a taxa da classe positiva fuja drasticamente da ordem esperada.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Criar pequenos DataFrames sintéticos em memória (sem CSV real, kaggle.json ou Drive).
# TODO: Testar colunas obrigatórias, tipos e faixas válidas de Amount/Time/Class.
# TODO: Testar detecção de nulos/Inf e validação da ordem temporal em Time.
