# Guia do Runner no Google Colab (GPU T4) — Nível 4 (`04-eurosat-vision-edge`)

Objetivo: treinar CNN, `MobileNetV3`/`ConvNeXt` e `ViT` na GPU T4 do Colab chamando exclusivamente os módulos `.py` de `src/`.

Consulte também [../../docs/colab_and_backup_workflow.md](../../docs/colab_and_backup_workflow.md).

## Passo a Passo Mínimo

1. **Selecionar runtime:** `GPU T4`.
2. **Montar o Google Drive** (`MyDrive/ml-portfolio/04-eurosat-vision-edge/`).
3. **Clonar/atualizar o repositório** do GitHub em `/content/ml-portfolio`.
4. **Definir variáveis de ambiente:**
   - `ML_DATA_DIR=/content/drive/MyDrive/ml-portfolio/04-eurosat-vision-edge/data`
   - `ML_ARTIFACTS_DIR=/content/drive/MyDrive/ml-portfolio/04-eurosat-vision-edge/artifacts`
5. **Instalar dependências faltantes** de `requirements.txt` (sem sobrescrever `torch`/`torchvision` CUDA do Colab e sem pacotes exclusivos do Windows).
6. **Executar os módulos oficiais a partir de `04-eurosat-vision-edge/`:**
   - `python -m src.train ...` (CNN do zero / `MobileNetV3` / `ConvNeXt` / `ViT`)
   - `python -m src.evaluate ...` (acurácia, F1-macro, matriz de confusão)
   - `python -m src.calibration ...` (ECE, curva de confiabilidade, *Temperature Scaling* em validação)
   - `python -m src.export ...` (FP32 vs. quantização INT8)
7. **Consolidar resultados** em `reports/ablation.md`, `reports/calibration_and_edge_benchmark.md` e `experiments/experiment_log.md` no GitHub.
