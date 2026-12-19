"""Contrato de dados de texto — Nível 5 (`05-ag-news-nlp-deploy`).

Responsabilidade
----------------
Validar o esquema (`text`, `label`), ausência de textos vazios/nulos,
distribuição de comprimento e ocorrência de duplicatas entre treino e teste.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Splits carregados de `data/raw/` (ou `ML_DATA_DIR`).

Saídas esperadas (a implementar):
    - Relatório de esquema, textos vazios, rótulos fora de `{0, 1, 2, 3}`,
      percentis de comprimento (tokens/caracteres) e duplicatas exatas entre
      treino e teste.
"""

# TODO: Validar colunas text e label (inteiros em {0, 1, 2, 3}).
# TODO: Detectar strings vazias, apenas espaços ou textos nulos.
# TODO: Checar duplicatas exatas/quase-exatas entre treino e validação/teste (anti-vazamento).
# TODO: Reportar distribuição de comprimento para apoiar a escolha de max_length.
