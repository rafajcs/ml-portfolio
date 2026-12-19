"""Configuração central — Nível 3 (`03-speech-commands-dsp`).

Responsabilidade
----------------
Centralizar caminhos multiplataforma (`pathlib.Path`, override `ML_DATA_DIR` e
`ML_ARTIFACTS_DIR`), seed global, parâmetros de áudio/DSP e definição das
classes de *Speech Commands*.

Contrato de entrada/saída esperado
----------------------------------
Entradas (opcionais via ambiente):
    - `ML_DATA_DIR`: override da raiz de `data/` (ex.: Google Drive no Colab).
    - `ML_ARTIFACTS_DIR`: override de checkpoints e artefatos `ONNX`/`TFLite`.

Saídas esperadas (a implementar):
    - `PROJECT_ROOT` e subdiretórios como `pathlib.Path`.
    - `SEED`, lista de classes alvo, `SAMPLE_RATE`, duração padrão (~1 s).
    - Parâmetros de extração DSP (`n_fft`, `hop_length`, bandas FFT, `n_mfcc`, `n_mels`).
"""

# TODO: Resolver PROJECT_ROOT via pathlib.Path e aplicar override ML_DATA_DIR / ML_ARTIFACTS_DIR.
# TODO: Definir SEED global, SAMPLE_RATE, duração alvo e classes do dataset.
# TODO: Definir parâmetros contratuais de FFT, MFCC e espectrograma Mel 2D.
