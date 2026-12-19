# Dados — Nível 5: AG News

> **Regra:** nunca versione datasets ou caches Hugging Face em `data/raw|interim|processed`.

## Origem e Metadados

- **Plataforma:** Hugging Face Datasets — `ag_news` (ou `fancyzhx/ag_news`).
- **Licença / Uso:** uso acadêmico / pesquisa (verificar termos no card oficial do Hugging Face).
- **Tamanho aproximado:** ~30 MB.
- **Volume:** ~120 mil notícias de treino, ~7,6 mil de teste, **4 classes** (`World`, `Sports`, `Business`, `Sci/Tech`).

## Como Obter via `datasets` (Hugging Face)

- Carregar via `datasets` apontando cache/persistência para `data/raw/` localmente ou para `ML_DATA_DIR` no Google Drive.
- Nunca commitar tokens do Hugging Face (usar variável de ambiente `HF_TOKEN` ou Colab Secrets quando aplicável).

## Espelhamento no Google Drive (Recomendado para Colab)

- Caminho sugerido no Drive: `MyDrive/ml-portfolio/05-ag-news-nlp-deploy/data/` (`ML_DATA_DIR`)
- Checkpoints / adaptadores LoRA / modelo final: `MyDrive/ml-portfolio/05-ag-news-nlp-deploy/artifacts/` (`ML_ARTIFACTS_DIR`)
