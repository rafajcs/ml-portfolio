"""Esqueleto de testes de integridade do pipeline — Nível 5 (`05-ag-news-nlp-deploy`).

Contratos a validar (pytest)
----------------------------
- Ausência de `NaN`/`Inf` nas saídas vetorizadas (`TF-IDF`) e nos logits/probs.
- Preservação exata da contagem de documentos e alinhamento de IDs/rótulos.
- Respeito estrito ao limite `max_length` na saída da tokenização.

Execução e independência de dados externos
------------------------------------------
- Executar sempre a partir da raiz do subprojeto via `python -m pytest tests`
  usando imports absolutos `from src.<modulo> import ...` (sem `sys.path`).
- Operar exclusivamente sobre **pequenos DataFrames/amostras textuais sintéticas em memória**,
  sem depender de `kaggle.json`, download prévio de datasets, pesos pré-treinados
  ou Google Drive — mantendo a suíte rápida e portável para futuro `git subtree split`.
"""

# TODO: Usar amostras textuais e tensores sintéticos em memória (sem dataset real, pesos ou Drive).
# TODO: Testar ausência de NaN/Inf em TF-IDF e saídas de probabilidade.
# TODO: Testar preservação da contagem de linhas/IDs e aderência a max_length.
