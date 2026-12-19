"""Esqueleto de testes de integridade do pipeline — Nível 3 (`03-speech-commands-dsp`).

Contratos a validar (pytest)
----------------------------
- Dimensões exatas das saídas `FFT`/energia, `MFCC` e espectrograma Mel 2D.
- Ausência de `NaN`/`Inf` após extração e normalização.
- Preservação da contagem de clipes e alinhamento de IDs/rótulos.
- Consistência de shape de entrada/saída após exportação (`ONNX`/`TFLite`).

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos arrays/tensores sintéticos em memória**,
  sem depender de `kaggle.json`, download prévio de datasets, pesos pré-treinados
  ou Google Drive — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Testar shapes determinísticos de FFT/MFCC e espectrograma Mel 2D com
#       arrays sintéticos em memória.
# TODO: Testar ausência de NaN/Inf pós-extração e preservação da contagem de amostras.
# TODO: Testar contrato de I/O de exportação usando um modelo sintético mínimo
#       em memória (sem pesos baixados/Drive).
