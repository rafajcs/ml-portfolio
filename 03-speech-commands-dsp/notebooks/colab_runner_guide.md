# Guia do Runner no Google Colab (GPU T4) — Nível 3 (`03-speech-commands-dsp`)

Objetivo: executar os módulos `.py` de `src/` na GPU T4 do Colab **sem duplicar lógica de treino/DSP dentro do notebook**.

Consulte também [../../docs/colab_and_backup_workflow.md](../../docs/colab_and_backup_workflow.md).

## Passo a Passo Mínimo

1. **Selecionar runtime:** `Ambiente de execução > Alterar tipo de ambiente de execução > GPU T4`.
2. **Montar o Google Drive:** apontando para a pasta de backup do projeto (`MyDrive/ml-portfolio/03-speech-commands-dsp/`).
3. **Clonar/atualizar o repositório** do GitHub no ambiente efêmero (`/content/ml-portfolio`).
4. **Definir variáveis de ambiente** antes de executar os módulos:
   - `ML_DATA_DIR=/content/drive/MyDrive/ml-portfolio/03-speech-commands-dsp/data`
   - `ML_ARTIFACTS_DIR=/content/drive/MyDrive/ml-portfolio/03-speech-commands-dsp/artifacts`
5. **Revisar e instalar dependências** faltantes de `requirements.txt` (sem sobrescrever `torch`/`torchaudio` CUDA pré-instalados no Colab e sem pacotes exclusivos do Windows).
6. **Executar os scripts oficiais a partir de `03-speech-commands-dsp/`:**
   - `python -m src.train ...` (treino da CNN compacta com Mel 2D)
   - `python -m src.evaluate ...` (F1-macro e matriz de confusão)
   - `python -m src.export ...` (exportação `ONNX`/`TFLite` — medir latência final também na CPU alvo local no Windows)
7. **Registrar métricas e artefatos:** atualizar `reports/ablation.md`, `reports/inference_benchmark.md` e `experiments/experiment_log.md` no repositório GitHub (não deixar resultados oficiais presos no output do Colab).
