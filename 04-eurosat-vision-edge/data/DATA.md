# Dados — Nível 4: EuroSAT

> **Regra:** nunca versione imagens, caches ou artefatos de `data/raw|interim|processed`.

## Origem e Metadados

- **Plataforma:** Hugging Face / Kaggle — *EuroSAT* (Sentinel-2, $64 \times 64$, ~27 mil amostras, 10 classes).
- **Licença:** MIT (conferir repositório/página oficial da distribuição utilizada).
- **Tamanho aproximado:**
  - Variante **RGB (base):** ~90 MB.
  - Variante **multiespectral 13 bandas (extensão futura):** ~2 GB (GeoTIFF).
- **Classes (10):** `AnnualCrop`, `Forest`, `HerbaceousVegetation`, `Highway`, `Industrial`, `Pasture`, `PermanentCrop`, `Residential`, `River`, `SeaLake`.

## Como Obter

- Via `datasets` do Hugging Face ou Kaggle CLI (conforme a fonte escolhida), salvando em `data/raw/` ou em `ML_DATA_DIR` no Google Drive.
- **Nota de split e risco espacial:** além do split estratificado entre as 10 classes, documentar a limitação de que a ausência de coordenadas geográficas em algumas distribuições RGB impede garantir disjunção espacial perfeita entre tiles vizinhos.

## Espelhamento no Google Drive (Recomendado para Colab)

- Caminho sugerido no Drive: `MyDrive/ml-portfolio/04-eurosat-vision-edge/data/` (`ML_DATA_DIR`)
- Checkpoints / modelos FP32 e INT8: `MyDrive/ml-portfolio/04-eurosat-vision-edge/artifacts/` (`ML_ARTIFACTS_DIR`)
