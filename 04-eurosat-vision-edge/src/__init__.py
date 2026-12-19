"""Pacote fonte do Nível 4 (`04-eurosat-vision-edge`).

Contrato global:
    - Todos os caminhos usam `pathlib.Path` relativos a `PROJECT_ROOT`.
    - Separação estrita de augmentations/normalização e calibração (*Temperature
      Scaling*) ajustada exclusivamente em validação.
"""

# TODO: Expor interfaces estáveis quando os módulos forem implementados.
