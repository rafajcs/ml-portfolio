"""Engenharia de atributos e pré-processamento por família — Nível 1 (`01-ames-housing-regression`).

Responsabilidade
----------------
Fornecer transformações compatíveis com interface de pipeline (`fit`/`transform`)
ajustadas **estritamente dentro da dobra de treino**, mantendo ramos separados
por família de modelo (linear vs. boosting de árvores).

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Tabela tabular validada pelo contrato (`src/data_contract.py`).
    - Metadados semânticos e mapeamentos ordinais de `src/config.py`.
    - Identificador de ramo (`linear` vs. `trees`) e flags de ablação por bloco.

Saídas esperadas (a implementar):
    - Pipeline/transformador compatível com `scikit-learn`, preservando contagem
      de linhas e alinhamento de `Id`, sem gerar `NaN`/`Inf`.
    - Ramo linear: escala + tratamento controlado de assimetria + encoding adequado.
    - Ramo árvores: limpeza semântica compartilhada sem imposições lineares desnecessárias.

Regras anti-vazamento
---------------------
- Imputação condicional por grupo, transformação de assimetria, escala, seleção
  de atributos e eventual `target encoding` (com suavização/regularização para
  alta cardinalidade como `Neighborhood`) devem ocorrer estritamente no `fit` da
  dobra de treino.
- Política de outliers: nunca remover linhas manualmente; expor eventual flag
  apenas para teste controlado via CV.
"""

# TODO: Fase 1 — Definir transformador mínimo de baseline para o modelo linear regularizado (Ridge).
# TODO: Fase 2 — Implementar bloco isolado de imputação condicional por grupo
#       (fit apenas no treino da dobra).
# TODO: Fase 2 — Implementar bloco isolado de mapeamento ordinal explícito.
# TODO: Fase 2 — Implementar atributos de domínio (área total real, idade na
#       venda, tempo desde reforma, banh./quarto, flags).
# TODO: Fase 2 — Implementar bloco isolado de transformação de assimetria (ramo linear).
# TODO: Fase 2 — Prever opção de target encoding suavizado e seleção de
#       atributos estritamente in-fold.
# TODO: Fase 3 — Separar builders de pré-processamento para ramo linear vs.
#       ramo de árvores (LightGBM/XGBoost/CatBoost).
