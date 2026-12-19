"""Configuração central e metadados semânticos — Nível 1 (`01-ames-housing-regression`).

Responsabilidade
----------------
Centralizar caminhos multiplataforma, variáveis de ambiente opcionais, seed
global, especificação da validação cruzada fixa e taxonomia semântica das ~79
colunas do dataset *Ames Housing*.

Contrato de entrada/saída esperado
----------------------------------
Entradas (opcionais via ambiente):
    - `ML_DATA_DIR`: override para a raiz de `data/` (ex.: Google Drive).
    - `ML_ARTIFACTS_DIR`: override para `artifacts/` e `experiments/runs/`.

Saídas esperadas (a implementar):
    - `PROJECT_ROOT` resolvido via `pathlib.Path(__file__).resolve().parent.parent`.
    - Caminhos derivados (`DATA_RAW_DIR`, `DATA_INTERIM_DIR`, `DATA_PROCESSED_DIR`,
      `RUNS_DIR`, `REPORTS_DIR`) sempre como objetos `pathlib.Path`.
    - `SEED` global propagável em todas as fases.
    - Definição da CV fixa: K-Fold estratificado por quantis do alvo em log
      $z = \\ln(1 + y)$ (5 ou 10 dobras) + caminho de persistência dos índices.
    - Metadados semânticos preenchidos a partir da leitura integral do dicionário
      oficial (Fase 0): colunas numéricas contínuas, discretas/códigos disfarçados,
      ordinais com hierarquia fixa, nominais e lista de nulos estruturais.
"""

# TODO: Definir PROJECT_ROOT via pathlib.Path e override opcional de
#       ML_DATA_DIR / ML_ARTIFACTS_DIR.
# TODO: Definir SEED global e parâmetros da CV fixa (n_splits=5 ou 10,
#       n_quantis para estratificação de log1p(y)).
# TODO: Fase 0 — Preencher ID_COL, TARGET_COL e listas semânticas
#       (contínuas, discretas/códigos, ordinais, nominais).
# TODO: Fase 0 — Registrar mapeamentos ordinais explícitos e colunas com NA
#       estrutural (conforme data_description.txt).
