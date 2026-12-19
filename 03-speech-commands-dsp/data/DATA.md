# Dados — Nível 3: Speech Commands

> **Regra:** nunca versione arquivos de áudio, caches Hugging Face ou artefatos em `data/raw|interim|processed`.

## Origem e Metadados

- **Plataforma:** Hugging Face Datasets — *Speech Commands* (ex.: `speech_commands`, versão `v0.02`).
- **Licença:** CC-BY-4.0 (conferir card oficial do dataset).
- **Tamanho aproximado:** ~2–3 GB (armazenar/espelhar no Google Drive para evitar downloads repetidos no Colab).
- **Volume:** ~100 mil clipes curtos de áudio (~1 s, mono, 16 kHz).
- **Splits oficiais:** divididos por falante (`speaker_id`) — preservar sempre para evitar vazamento de voz entre treino e teste.

## Como Obter via `datasets` (Hugging Face)

- Utilizar a biblioteca `datasets` em script/notebook controlado gravando em `data/raw/` localmente ou em `ML_DATA_DIR` no Google Drive.
- Não incluir lógica de download hardcoded com caminhos absolutos; resolver sempre via `src/config.py`.

## Espelhamento no Google Drive (Recomendado para Colab)

- Caminho sugerido no Drive: `MyDrive/ml-portfolio/03-speech-commands-dsp/data/`
- Variável de ambiente: `ML_DATA_DIR`
- Artefatos/checkpoints/modelos exportados: `MyDrive/ml-portfolio/03-speech-commands-dsp/artifacts/` (`ML_ARTIFACTS_DIR`)
