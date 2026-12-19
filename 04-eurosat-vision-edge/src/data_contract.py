"""Contrato de dados de imagens — Nível 4 (`04-eurosat-vision-edge`).

Responsabilidade
----------------
Validar integridade, dimensões ($64 \\times 64 \\times 3$ na base RGB), faixas de
pixel, rótulos válidos (10 classes) e riscos de duplicatas ou vazamento
espacial/geográfico entre tiles Sentinel-2 vizinhos.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Diretório/manifesto das imagens em `data/raw/` (ou `ML_DATA_DIR`).

Saídas esperadas (a implementar):
    - Relatório de imagens corrompidas, dimensões inesperadas ou pixels `NaN`/`Inf`.
    - Checagem de duplicatas exatas/quase-exatas entre splits.
    - Alerta documental sobre risco de vazamento espacial caso metadados
      geográficos não estejam disponíveis para agrupamento no split.
"""

# TODO: Validar resolução (64x64), canais (3 na base RGB) e faixas válidas de pixel.
# TODO: Validar mapeamento das 10 classes e proporções após split estratificado.
# TODO: Incluir checagem de duplicatas entre splits e registro de risco de vazamento espacial.
