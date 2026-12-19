"""Pacote fonte do Nível 1 (`01-ames-housing-regression`).

Reúne módulos de responsabilidade única para contrato de dados, engenharia de
atributos, treino/validação cruzada e avaliação/auditoria do problema *Ames
Housing Regression* (Kaggle).

Contrato global:
    - Todos os caminhos usam `pathlib.Path` relativos a `PROJECT_ROOT`.
    - Nenhum módulo deve depender de execução fora de ordem em `notebooks/`.
"""

# TODO: Exportar apenas interfaces estáveis caso necessário nas fases seguintes.
