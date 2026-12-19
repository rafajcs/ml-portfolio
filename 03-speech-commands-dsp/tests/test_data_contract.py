"""Esqueleto de testes de contrato de dados — Nível 3 (`03-speech-commands-dsp`).

Contratos a validar (pytest)
----------------------------
- Taxa de amostragem esperada, canal mono e duração padronizada dos clipes.
- Rótulos pertencem estritamente ao conjunto de classes configurado.
- Ausência de formas de onda vazias, truncadas fora do contrato ou com `NaN`/`Inf`.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos arrays/tensores sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets ou Google Drive
  — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Usar ondas sintéticas curtas em memória (sem WAV real, download ou Drive).
# TODO: Testar validação de sample_rate, canais e rótulos válidos.
# TODO: Testar detecção de NaN/Inf e clipes vazios.
