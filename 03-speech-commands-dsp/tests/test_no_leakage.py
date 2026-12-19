"""Esqueleto de testes anti-vazamento — Nível 3 (`03-speech-commands-dsp`).

Contratos a validar (pytest)
----------------------------
- Disjunção estrita de `speaker_id` entre treino, validação e teste (nenhum
  falante compartilhado entre splits).
- Estatísticas de normalização de espectro/features ajustadas exclusivamente no
  treino não se alteram ao transformar validação/teste.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos arrays/DataFrames sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Criar pequenos arrays/DataFrames sintéticos em memória (sem áudio real, download ou Drive).
# TODO: Testar que sobreposição de speaker_id entre splits dispara falha explícita.
# TODO: Testar invariância dos parâmetros de normalização frente a alterações na validação/teste.
