"""Esqueleto de testes anti-vazamento — Nível 5 (`05-ag-news-nlp-deploy`).

Contratos a validar (pytest)
----------------------------
- O vocabulário e pesos IDF do `TF-IDF` são ajustados exclusivamente no treino
  e não mudam ao transformar textos inéditos de validação/teste.
- Checagem explícita detecta duplicatas exatas entre treino e teste.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames/amostras textuais sintéticas em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Usar amostras textuais sintéticas em memória (sem dataset real, download ou Drive).
# TODO: Testar invariância do vocabulário/IDF após adicionar textos novos no conjunto de teste.
# TODO: Testar que a checagem anti-duplicata sinaliza sobreposição de textos entre splits.
