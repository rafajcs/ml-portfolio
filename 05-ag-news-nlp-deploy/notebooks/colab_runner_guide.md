# Guia do Runner no Google Colab (GPU T4) — Nível 5 (`05-ag-news-nlp-deploy`)

Objetivo: executar *full fine-tuning* e **LoRA (`peft`)** de `DistilBERT` na GPU T4 do Colab invocando diretamente os módulos `.py` de `src/`.

Consulte também [../../docs/colab_and_backup_workflow.md](../../docs/colab_and_backup_workflow.md).

## Passo a Passo Mínimo

1. **Selecionar runtime:** `GPU T4`.
2. **Montar o Google Drive** (`MyDrive/ml-portfolio/05-ag-news-nlp-deploy/`).
3. **Clonar/atualizar o repositório** do GitHub em `/content/ml-portfolio`.
4. **Configurar variáveis de ambiente:**
   - `ML_DATA_DIR=/content/drive/MyDrive/ml-portfolio/05-ag-news-nlp-deploy/data`
   - `ML_ARTIFACTS_DIR=/content/drive/MyDrive/ml-portfolio/05-ag-news-nlp-deploy/artifacts`
   - Se for publicar no Hugging Face Hub futuramente, armazenar `HF_TOKEN` em **Colab Secrets** (nunca no repositório).
5. **Instalar dependências faltantes** de `requirements.txt` (sem sobrescrever `torch` CUDA do Colab e sem pacotes exclusivos do Windows).
6. **Executar os scripts oficiais a partir de `05-ag-news-nlp-deploy/`:**
   - `python -m src.train ...` (`tfidf_linear` | `distilbert_full` | `distilbert_lora`)
   - `python -m src.evaluate ...` (F1-macro, matriz de confusão, erros entre classes próximas)
7. **Registrar métricas obrigatórias** em `reports/ablation.md` e `experiments/experiment_log.md`: **F1-macro**, **tempo por época**, **pico de VRAM** e **contagem de parâmetros treináveis**.
