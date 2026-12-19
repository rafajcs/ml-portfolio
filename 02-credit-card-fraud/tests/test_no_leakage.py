"""Esqueleto de testes anti-vazamento — Nível 2 (`02-credit-card-fraud`).

Contratos a validar (pytest)
----------------------------
- `SMOTE` e undersampling (`imbalanced-learn`) ocorrem **estritamente** dentro
  do treino de cada dobra — nenhuma amostra sintética ou remoção afeta a dobra
  de validação/teste.
- Estatísticas de escala de `Amount`/`Time` e `scale_pos_weight` ajustados no
  treino não se alteram quando validação/teste recebem valores extremos.
- Checagem explícita de disjunção de índices (e respeito à ordem temporal
  quando o split temporal estiver ativo).

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Criar pequenos DataFrames sintéticos em memória (sem CSV real, kaggle.json ou Drive).
# TODO: Garantir que o resampling via imbalanced-learn nunca seja aplicado ao
#       conjunto de validação/teste.
# TODO: Testar invariância dos scalers de Amount/Time frente a perturbações na validação/teste.
# TODO: Testar que split temporal não permite amostras futuras no conjunto de treino.
