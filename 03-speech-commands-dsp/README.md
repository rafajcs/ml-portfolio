# Nível 3 — Speech Commands DSP & Edge (`03-speech-commands-dsp`)

> **Status:** Scaffolding pronto. Nenhuma solução implementada e nenhuma métrica preenchida (`—`).

---

## 1. Problema, Domínio e Métrica Alvo

- **Plataforma / Dataset:** Hugging Face — *Speech Commands* (~100 mil clipes de áudio curtos de ~1 s).
- **Tarefa:** Classificação multiclasse de comandos de voz (DSP 1D → representação tempo-frequência 2D).
- **Métrica principal:** **F1-macro** + **matriz de confusão** por classe.
- **Engenharia de inferência (objetivo complementar):** exportação para `ONNX` ou `TFLite` com medição de **tamanho do arquivo (KB/MB)**, **latência na CPU** e **delta de acurácia/F1 pós-exportação**.
- **Ambiente alvo:** desenvolvimento e benchmark de inferência CPU no Windows; treino da CNN 2D na **GPU T4 do Google Colab** quando necessário.

---

## 2. Contrato de Dados e Riscos de Vazamento

Consulte [data/DATA.md](data/DATA.md) e [notebooks/colab_runner_guide.md](notebooks/colab_runner_guide.md).

- **Contrato de áudio:** taxa de amostragem consistente (ex.: 16 kHz), canal mono, padronização de duração (~1 s) e conjunto explícito de rótulos válidos (incluindo classes de controle como `unknown`/`silence`, se adotadas).
- **Risco crítico de vazamento por falante (`speaker_id`):** o mesmo locutor **não pode** aparecer simultaneamente em treino e validação/teste; respeitar splits oficiais por falante.
- **Normalização de espectro / estatísticas:** médias e desvios de características FFT/MFCC ou espectrogramas Mel devem ser ajustados **estritamente** no conjunto de treino.

---

## 3. Arquitetura do Pipeline

Comparação entre duas abordagens distintas:
1. **DSP Clássico (1D / estatístico):** `FFT` / energia por banda e coeficientes `MFCC` → `RandomForest` ou `MLP`.
2. **Representação Tempo-Frequência (2D):** espectrograma Mel (2D) → **CNN compacta** (GPU T4 no Colab).

### Módulos em `src/` (apenas contratos/stubs)

- `src/config.py` — caminhos (`pathlib.Path`, `PROJECT_ROOT`, override `ML_DATA_DIR`/`ML_ARTIFACTS_DIR`), seed global, parâmetros DSP (`sample_rate`, `n_fft`, `hop_length`, `n_mfcc`, `n_mels`) e classes.
- `src/data_contract.py` — verificação de taxa de amostragem, duração/canais, rótulos válidos e disjunção de `speaker_id`.
- `src/features.py` — extração de `FFT`/energia por banda, `MFCC` e espectrograma Mel 2D (normalização ajustada apenas no treino).
- `src/train.py` — treino e comparação DSP clássico (`RandomForest`/`MLP`) vs. CNN compacta em Mel 2D, salvando checkpoints/métricas em `ML_ARTIFACTS_DIR`.
- `src/evaluate.py` — **F1-macro**, matriz de confusão e diagnóstico de pares de comandos confundidos.
- `src/export.py` — exportação para **`ONNX` ou `TFLite`** e benchmark de tamanho (KB/MB), latência CPU e delta de acurácia/F1 pós-exportação.

---

## 4. Tabela de Ablação

Tabela completa em [reports/ablation.md](reports/ablation.md).

| Experimento / Fase | Hipótese Testada | Alteração Isolada | F1-macro (Média ± DP) | Tempo de Treino | Delta vs. Baseline | Decisão e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_dsp_rf` | Baseline DSP clássico | `FFT`/energia + `MFCC` → `RandomForest` | — | — | — (ref.) | — |
| `exp_001_dsp_mlp` | Modelo denso sobre DSP | `FFT`/energia + `MFCC` → `MLP` | — | — | — | — |
| `exp_002_mel_cnn` | Representação 2D fim-a-fim | Espectrograma Mel 2D → CNN compacta | — | — | — | — |

### Engenharia de Inferência (`ONNX` / `TFLite`)

Template dedicado em [reports/inference_benchmark.md](reports/inference_benchmark.md).

| Modelo / Formato | Tamanho (KB/MB) | Latência Média CPU (ms) | Latência p95 CPU (ms) | Acurácia / F1 Pré-Export | Acurácia / F1 Pós-Export | Delta Pós-Exportação |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CNN PyTorch (FP32)` | — | — | — | — | — | — (ref.) |
| `ONNX` | — | — | — | — | — | — |
| `TFLite` | — | — | — | — | — | — |

---

## 5. Análise de Erros e Limitações de Generalização

Roteiro completo em [reports/error_analysis.md](reports/error_analysis.md).

- **Pares de palavras mais confundidos (matriz de confusão):** —
- **Sensibilidade a ruído de fundo / volume / sotaque:** —
- **Limitações de domínio:** vocabulário fechado de comandos curtos (~1 s); desempenho em microfones de baixa qualidade e ambientes reverberantes requer validação externa.

---

## 6. Como Reproduzir (Windows PowerShell + Colab T4)

```powershell
# Ambiente local (Windows PowerShell)
Set-Location .\03-speech-commands-dsp
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r .\requirements.txt

# Testes e execução futura (após implementação)
# python -m pytest tests
# python -m src.train
# python -m src.evaluate
# python -m src.export
```

Para treinar a CNN 2D na GPU T4 do Google Colab sem duplicar código, siga [notebooks/colab_runner_guide.md](notebooks/colab_runner_guide.md).
