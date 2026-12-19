"""Configuração central — Nível 2 (`02-credit-card-fraud`).

Responsabilidade
----------------
Centralizar caminhos multiplataforma (`pathlib.Path`, override `ML_DATA_DIR` e
`ML_ARTIFACTS_DIR`), seed global, configuração de splits (estratificado e
checagem temporal em `Time`) e pesos de custo para o trade-off FN vs. FP.

Contrato de entrada/saída esperado
----------------------------------
Entradas (opcionais via ambiente):
    - `ML_DATA_DIR`: override da raiz de `data/`.
    - `ML_ARTIFACTS_DIR`: override de `artifacts/` / `experiments/runs/`.

Saídas esperadas (a implementar):
    - `PROJECT_ROOT` e subdiretórios como `pathlib.Path`.
    - `SEED`, `TARGET_COL` (`Class`), `TIME_COL` (`Time`), `AMOUNT_COL` (`Amount`).
    - Definição de folds estratificados e parâmetros de avaliação temporal.
    - Parâmetros explícitos de custo relativo FN vs. FP para ajuste de limiar.
"""

# TODO: Resolver PROJECT_ROOT com pathlib.Path e aplicar override ML_DATA_DIR / ML_ARTIFACTS_DIR.
# TODO: Definir SEED global, nomes das colunas e parâmetros do StratifiedKFold.
# TODO: Definir configuração opcional de split temporal (checar vazamento
#       futuro -> passado em Time).
# TODO: Definir pesos relativos de falso negativo vs. falso positivo para seleção de limiar.
