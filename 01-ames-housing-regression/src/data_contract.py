"""Contrato de dados e verificação de drift — Nível 1 (`01-ames-housing-regression`).

Responsabilidade
----------------
Validar estrutural e semanticamente os conjuntos de treino e teste brutos de
*Ames Housing* antes de qualquer transformação ou modelagem.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Caminhos `pathlib.Path` para `train.csv` e `test.csv` em `data/raw/`
      (ou override via `ML_DATA_DIR`).
    - Taxonomia semântica e faixas válidas definidas em `src/config.py`.

Saídas esperadas (a implementar):
    - Relatório estruturado de validação (esquema, tipos, colunas obrigatórias,
      unicidade de `Id` e ausência de sobreposição treino/teste).
    - Checagem de faixas fisicamente válidas (ex.: áreas não negativas, anos
      coerentes entre construção/reforma/venda).
    - Separação explícita entre nulos estruturais (`NA` = característica ausente)
      e faltantes reais.
    - Relatório de drift treino vs. teste e lista de categorias exclusivas do teste.
"""

# TODO: Fase 0 — Definir esquema esperado, tipos e colunas obrigatórias de treino e teste.
# TODO: Fase 0 — Implementar checagem de unicidade de IDs e ausência de
#       sobreposição entre treino e teste.
# TODO: Fase 0 — Implementar validação de faixas fisicamente válidas (datas, áreas, contagens).
# TODO: Fase 0 — Implementar auditoria de nulos estruturais vs. faltantes reais.
# TODO: Fase 0 — Implementar detecção de categorias exclusivas no teste e
#       drift simples treino vs. teste.
