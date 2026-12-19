"""Esqueleto de testes anti-vazamento — Nível 4 (`04-eurosat-vision-edge`).

Contratos a validar (pytest)
----------------------------
- *Data augmentation* aleatória **nunca** é aplicada em validação ou teste.
- Estatísticas de normalização (quando calculadas do dataset) dependem apenas
  do conjunto de treino.
- O ajuste de *Temperature Scaling* ($T$) utiliza exclusivamente validação e
  nunca acessa o conjunto de teste.
- Ausência de IDs/grupos sobrepostos entre treino, validação e teste.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos tensores/arrays sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Usar tensores/arrays sintéticos em memória (sem dataset real, kaggle.json ou Drive).
# TODO: Garantir que pipeline de validação/teste seja determinístico (sem augmentation aleatória).
# TODO: Testar que Temperature Scaling não altera resultado quando logits de teste são modificados.
# TODO: Testar disjunção de índices/IDs entre treino, validação e teste.
