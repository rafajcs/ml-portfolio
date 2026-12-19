"""Esqueleto de testes de integridade do pipeline — Nível 1 (`01-ames-housing-regression`).

Contratos a validar (pytest)
----------------------------
- Ausência total de `NaN` e `Inf` após transformação nos ramos linear e árvores.
- Preservação exata da contagem de linhas e da ordem/alinhamento dos `Id`s.
- Estabilidade frente a categorias inéditas no conjunto de teste/validação.
- Formato de submissão compatível com o exigido pelo Kaggle (colunas, tipos,
  contagem de linhas e previsões finitas/positivas).

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Criar fixtures com pequenos DataFrames sintéticos em memória
#       (nulos estruturais, reais e categoria inédita).
# TODO: Testar ausência de NaN/Inf pós-transformação em ambos os ramos (linear e árvores).
# TODO: Testar preservação de contagem de linhas e alinhamento de IDs.
# TODO: Testar contrato do gerador de submissão Kaggle (colunas, tipos, não negatividade).
