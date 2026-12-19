"""Avaliação, correlação de resíduos OOF e insumos SHAP — Nível 1 (`01-ames-housing-regression`).

Responsabilidade
----------------
Calcular métricas finais consistentes com o problema, analisar a diversidade dos
resíduos OOF para ensembling e produzir os insumos quantitativos e qualitativos
da auditoria da Fase 5.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Alvo real $y$ (e $z = \\ln(1+y)$) e previsões OOF/teste persistidas em `RUNS_DIR`.
    - Identificadores (`Id`), índices de dobra e metadados (`Neighborhood`, `SaleCondition`).
    - Modelo(s) ajustado(s) para extração de valores `SHAP` (Fase 5).

Saídas esperadas (a implementar):
    - RMSE em log / RMSLE em $y$ por dobra, média e desvio-padrão.
    - Nota diagnóstica sobre a inversão $e^{\\hat{z}}-1$: ela aproxima a mediana
      condicional sob a hipótese de que $\\ln(1+Y) \\mid X$ tem distribuição
      próxima de simétrica; caso os resíduos em log apresentem assimetria
      relevante, o desvio deve ser verificado e registrado na análise de erro
      (Fases 1 e 5). Registrar também o viés caso a métrica de negócio fosse
      RMSE em dólares.
    - Matriz de **correlação dos resíduos OOF** (não das previsões) entre modelos.
    - Insumos da Fase 5: top 10 piores resíduos absolutos e 10 piores relativos,
      erro estratificado por bairro, condição de venda e faixa de preço, e
      artefatos para gráficos SHAP globais/locais em `reports/figures/`.
"""

# TODO: Fase 1 — Definir cálculo de RMSE em log1p(y) / RMSLE em y com
#       validação de não negatividade após expm1.
# TODO: Fases 1 e 5 — Checar assimetria dos resíduos em log (hipótese de
#       simetria aproximada de ln(1+Y)|X para expm1).
# TODO: Documentar/reportar diferença entre mediana condicional (RMSLE) e média
#       condicional (RMSE em dólares).
# TODO: Fase 4 — Calcular matriz de correlação dos resíduos OOF
#       (y_true - y_pred em log) para apoiar ensembling.
# TODO: Fase 5 — Gerar insumos de explicabilidade global e local com SHAP
#       (sem acoplar lógica em notebooks).
# TODO: Fase 5 — Extrair top 10 piores resíduos absolutos e top 10 piores
#       relativos com contexto do imóvel.
# TODO: Fase 5 — Estratificar erro por Neighborhood, SaleCondition e faixas de SalePrice.
