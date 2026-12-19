"""Contrato de dados e checagem temporal — Nível 2 (`02-credit-card-fraud`).

Responsabilidade
----------------
Validar o esquema das ~285 mil transações (`Time`, `V1`–`V28`, `Amount`, `Class`),
faixas válidas, severidade de desbalanceamento (~0,17% fraudes) e eventual
ordenação/dependência temporal na coluna `Time`.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Caminho `pathlib.Path` para o CSV bruto em `data/raw/` (ou `ML_DATA_DIR`).

Saídas esperadas (a implementar):
    - Relatório de esquema, nulos, duplicatas exatas e tipos numéricos.
    - Checagem de domínio (`Amount >= 0`, `Time` monotônico/não negativo, `Class` em `{0, 1}`).
    - Auditoria da taxa de fraudes por janela de `Time` (apoio à decisão entre
      split estratificado puro e split temporal).
"""

# TODO: Validar presença e tipos de Time, V1..V28, Amount e Class.
# TODO: Verificar ausência de nulos/Inf e checar transações duplicadas.
# TODO: Checar distribuição temporal de fraudes em Time para prevenir vazamento futuro -> passado.
# TODO: Reportar drift simples de Amount e V1..V28 entre splits.
