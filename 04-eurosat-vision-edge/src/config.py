"""Configuração central — Nível 4 (`04-eurosat-vision-edge`).

Responsabilidade
----------------
Centralizar caminhos multiplataforma (`pathlib.Path`, override `ML_DATA_DIR` e
`ML_ARTIFACTS_DIR`), seed global, definição das 10 classes *EuroSAT* e suporte
à variante base **RGB** (com nota/flag para extensão futura de **13 bandas**).

Contrato de entrada/saída esperado
----------------------------------
Entradas (opcionais via ambiente):
    - `ML_DATA_DIR`: override da raiz de `data/` (ex.: Google Drive no Colab).
    - `ML_ARTIFACTS_DIR`: override de checkpoints, modelos FP32/INT8 e métricas.

Saídas esperadas (a implementar):
    - `PROJECT_ROOT` e subdiretórios como `pathlib.Path`.
    - `SEED`, `IMAGE_SIZE` (64x64), `CHANNELS` (3 para RGB; nota para 13 bandas).
    - Lista oficial das 10 classes e parâmetros de split estratificado.
"""

# TODO: Resolver PROJECT_ROOT com pathlib.Path e aplicar override ML_DATA_DIR / ML_ARTIFACTS_DIR.
# TODO: Definir SEED global, IMAGE_SIZE=(64, 64), modo base RGB
#       (e placeholder de extensão 13 bandas).
# TODO: Listar as 10 classes oficiais do EuroSAT e proporções de split
#       estratificado treino/val/teste.
