"""Esqueleto de testes de contrato de dados — Nível 1 (`01-ames-housing-regression`).

Contratos a validar (pytest)
----------------------------
- Presença de todas as colunas obrigatórias em treino e teste (e ausência de
  `SalePrice` no teste).
- Tipos compatíveis com a classificação semântica definida em `src/config.py`.
- Faixas fisicamente válidas (ex.: áreas >= 0, anos de construção/reforma/venda
  coerentes, `SalePrice` estritamente positivo).
- Unicidade de `Id` e ausência de sobreposição de `Id` entre treino e teste.
- Consistência do tratamento de nulos estruturais vs. faltantes reais.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Criar fixtures com pequenos DataFrames sintéticos em memória
#       (sem CSV real, kaggle.json ou Drive).
# TODO: Testar validação de colunas obrigatórias e tipos esperados via
#       `from src.data_contract import ...`.
# TODO: Testar detecção de valores fora de faixa fisicamente válida.
# TODO: Testar unicidade de IDs e sinalização de categorias exclusivas no teste.
