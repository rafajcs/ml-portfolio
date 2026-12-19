"""Esqueleto de testes de contrato de dados — Nível 4 (`04-eurosat-vision-edge`).

Contratos a validar (pytest)
----------------------------
- Dimensões esperadas ($64 \\times 64 \\times 3$ na variante RGB base).
- Faixas válidas de pixel e ausência de imagens vazias/corrompidas.
- Conjunto fechado das 10 classes oficiais do *EuroSAT*.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos tensores/imagens sintéticas em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Criar tensores/imagens sintéticas em memória (sem dataset real,
#       kaggle.json ou Drive).
# TODO: Testar validação de dimensões, canais e faixas de pixel.
# TODO: Testar validação dos rótulos das 10 classes.
