"""Stub da aplicação de deploy (Gradio / Hugging Face Spaces) — Nível 5 (`05-ag-news-nlp-deploy`).

Responsabilidade
----------------
Expor uma interface web simples (Gradio) para inferência interativa do modelo
classificador de notícias (*AG News*) selecionado após ablação.

Contrato de entrada/saída esperado
----------------------------------
Entrada:
    - Texto bruto da notícia (`str`), não vazio, truncado conforme `max_length`
      definido em `src/config.py`.
    - Caminho do artefato/adaptador LoRA carregado via `ML_ARTIFACTS_DIR` ou
      identificador no Hugging Face Hub.

Saída:
    - Classe prevista entre `{World, Sports, Business, Sci/Tech}`.
    - Probabilidades por classe (formatadas para exibição na UI Gradio).

Observações
-----------
- Não incluir lógica de treino neste módulo.
- Nunca hardcodar tokens do Hugging Face (ler de variáveis de ambiente/Secrets).
"""

# TODO: Definir carregamento seguro do modelo/adaptador LoRA selecionado (sem tokens hardcoded).
# TODO: Validar entrada vazia/extrema e aplicar tokenização com o mesmo max_length de src/config.py.
# TODO: Construir interface Gradio retornando rótulo previsto e probabilidades por classe.
# TODO: Adicionar exemplos ilustrativos neutros e nota resumida das limitações do Model Card.
