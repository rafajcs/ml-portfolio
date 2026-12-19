"""Configuração central — Nível 5 (`05-ag-news-nlp-deploy`).

Responsabilidade
----------------
Centralizar caminhos multiplataforma (`pathlib.Path`, override `ML_DATA_DIR` e
`ML_ARTIFACTS_DIR`), seed global, rótulos das 4 categorias *AG News*,
identificador do modelo base (`DistilBERT`), `max_length` e parâmetros LoRA.

Contrato de entrada/saída esperado
----------------------------------
Entradas (opcionais via ambiente):
    - `ML_DATA_DIR`: override da raiz de `data/` (ex.: Google Drive no Colab).
    - `ML_ARTIFACTS_DIR`: override de checkpoints, adaptadores LoRA e métricas.

Saídas esperadas (a implementar):
    - `PROJECT_ROOT` e subdiretórios como `pathlib.Path`.
    - `SEED`, `CLASS_NAMES` (`World`, `Sports`, `Business`, `Sci/Tech`).
    - `MODEL_NAME` (`distilbert-base-uncased` ou variante escolhida) e `MAX_LENGTH`.
    - Configuração LoRA (`r`, `lora_alpha`, `lora_dropout`, `target_modules`).
"""

# TODO: Resolver PROJECT_ROOT com pathlib.Path e aplicar override ML_DATA_DIR / ML_ARTIFACTS_DIR.
# TODO: Definir SEED global, nomes das 4 classes, MODEL_NAME e MAX_LENGTH contratual.
# TODO: Definir estrutura de hiperparâmetros para baseline TF-IDF, full fine-tuning e LoRA (peft).
