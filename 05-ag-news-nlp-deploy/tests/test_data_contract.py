"""Esqueleto de testes de contrato de dados — Nível 5 (`05-ag-news-nlp-deploy`).

Contratos a validar (pytest)
----------------------------
- Presença de `text` (string não vazia) e `label` (inteiro em `{0, 1, 2, 3}`).
- Rejeição/sinalização de textos vazios, compostos apenas por espaços ou nulos.
- Detecção de rótulos inválidos fora das 4 classes oficiais de *AG News*.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames/amostras textuais sintéticas em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Usar amostras textuais sintéticas curtas em memória (sem dataset real, download ou Drive).
# TODO: Testar validação de esquema, strings vazias e conjunto de rótulos.
