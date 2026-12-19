"""Avaliação PR-AUC e ajuste de limiar (FN vs. FP) — Nível 2 (`02-credit-card-fraud`).

Responsabilidade
----------------
Avaliar modelos exclusivamente por métricas adequadas a desbalanceamento severo
(**PR-AUC** como métrica principal; nunca acurácia global), selecionar limiar
operacional modelando o trade-off FN vs. FP e gerar insumos para análise de erro.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Rótulos reais (`Class`), scores contínuos OOF, `Amount` e `Time`.
    - Pesos/custos de falso negativo e falso positivo definidos em `src/config.py`.

Saídas esperadas (a implementar):
    - PR-AUC (Average Precision) por dobra, média e desvio-padrão.
    - Curva Precision-Recall e tabela de trade-off de limiar (FN, FP, custo).
    - Estratificação de FN/FP por faixa de `Amount` e janela de `Time`.
"""

# TODO: Implementar cálculo de PR-AUC / Average Precision (proibir acurácia
#       global como critério principal).
# TODO: Implementar busca de limiar ótimo sob matriz de custo FN vs. FP
#       (ajustado apenas em OOF/validação).
# TODO: Gerar insumos de curva Precision-Recall e matriz de confusão no limiar escolhido.
# TODO: Estratificar erros (FN e FP) por faixa de Amount e janela de Time.
