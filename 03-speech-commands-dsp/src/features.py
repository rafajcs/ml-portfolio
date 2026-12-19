"""Extração DSP (1D) e espectrograma Mel (2D) — Nível 3 (`03-speech-commands-dsp`).

Responsabilidade
----------------
Fornecer extratores determinísticos e compatíveis com pipeline para os dois
ramos de modelagem:
    1. DSP clássico: `FFT` / energia por banda e coeficientes `MFCC` (1D/agregado).
    2. Tempo-frequência: espectrograma Mel (2D) para a CNN compacta.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Forma de onda 1D padronizada e parâmetros de `src/config.py`.

Saídas esperadas (a implementar):
    - Vetor de atributos DSP (sem `NaN`/`Inf`) para `RandomForest`/`MLP`.
    - Tensor 2D Mel (dimensões fixas) para CNN compacta.
    - Normalização ajustada exclusivamente com estatísticas do conjunto de treino.
"""

# TODO: Implementar extração de energia por banda FFT e coeficientes MFCC (ramo DSP clássico).
# TODO: Implementar extração de espectrograma Mel 2D com padding/corte determinístico (~1 s).
# TODO: Garantir que média/desvio de normalização sejam ajustados apenas no treino.
