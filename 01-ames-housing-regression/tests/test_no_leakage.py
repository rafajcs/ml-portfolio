"""Esqueleto de testes anti-vazamento — Nível 1 (`01-ames-housing-regression`).

Contratos a validar (pytest)
----------------------------
- Estatísticas aprendidas no `fit` (imputação condicional por grupo, scaler,
  transformação de assimetria, codificações e `target encoding` suavizado) não
  se alteram ao transformar validação/teste com valores extremos.
- Previsões e transformações de uma amostra de validação não dependem de outras
  amostras do lote de validação/teste.
- Seleção de atributos (se habilitada) utiliza exclusivamente índices da dobra
  de treino.
- Índices da CV fixa são disjuntos entre treino e validação em todas as dobras.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Criar pequenos DataFrames sintéticos em memória (sem CSV real, kaggle.json ou Drive).
# TODO: Testar invariância de parâmetros ajustados após alterar valores no
#       conjunto de validação/teste.
# TODO: Testar isolamento de target encoding suavizado e imputação condicional
#       por grupo entre dobras.
# TODO: Testar disjunção e reprodutibilidade (mesma seed) dos índices da CV
#       estratificada por quantis.
