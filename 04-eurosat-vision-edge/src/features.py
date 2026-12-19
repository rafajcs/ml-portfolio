"""Transformações e augmentations de visão — Nível 4 (`04-eurosat-vision-edge`).

Responsabilidade
----------------
Construir pipelines de pré-processamento e *data augmentation* garantindo
separação estrita entre treino (com augmentation) e validação/teste (apenas
redimensionamento/normalização determinísticos).

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Imagem RGB (ou nota futura para 13 bandas), modo (`train` vs. `eval`) e
      estatísticas de normalização (da dobra de treino ou backbone pré-treinado).

Saídas esperadas (a implementar):
    - Tensores prontos para `CNN`, `MobileNetV3`/`ConvNeXt` ou `ViT`, sem
      `NaN`/`Inf` e respeitando o tamanho esperado por cada arquitetura.
"""

# TODO: Definir transformações de treino com augmentation adequada a imagens
#       aéreas (sem violar invariâncias).
# TODO: Definir transformações determinísticas de validação/teste (zero augmentation aleatória).
# TODO: Suportar normalização compatível com backbones timm/transformers e
#       com estatísticas do treino.
