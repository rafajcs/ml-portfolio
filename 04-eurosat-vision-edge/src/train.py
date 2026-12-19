"""Orquestração de treino (CNN vs. MobileNetV3/ConvNeXt vs. ViT) — Nível 4 (`04-eurosat-vision-edge`).

Responsabilidade
----------------
Treinar e comparar, sobre o mesmo split estratificado:
    1. CNN simples do zero.
    2. Backbone convolucional eficiente (`MobileNetV3` ou `ConvNeXt`).
    3. Vision Transformer (`ViT`) via `timm` / `transformers` (GPU T4 no Colab).

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Configuração de `src/config.py`, transformações de `src/features.py` e
      identificador de arquitetura.

Saídas esperadas (em `RUNS_DIR` / `ML_ARTIFACTS_DIR`, gitignorado):
    - Checkpoints do melhor modelo em validação e logits brutos de validação e
      teste (necessários para calibração em `src/calibration.py`).
    - Métricas por época, tempo de treino e seed propagada.
"""

# TODO: Implementar split estratificado fixo (e documentar nota de risco espacial).
# TODO: Orquestrar baseline CNN simples do zero.
# TODO: Orquestrar transfer learning com MobileNetV3 ou ConvNeXt (timm/torchvision).
# TODO: Orquestrar fine-tuning de ViT (timm/transformers) suportando GPU T4 no Colab.
# TODO: Persistir logits de validação/teste em ML_ARTIFACTS_DIR para calibração e exportação.
