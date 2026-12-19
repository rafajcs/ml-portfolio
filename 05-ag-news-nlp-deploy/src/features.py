"""Vetorização (`TF-IDF`) e tokenização (`DistilBERT`) — Nível 5 (`05-ag-news-nlp-deploy`).

Responsabilidade
----------------
Preparar os dois ramos de representação textual:
    1. `TF-IDF` ajustado **estritamente** no treino (baseline linear forte).
    2. Tokenização `DistilBERT` com `max_length` e padding contratuais.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Textos brutos validados e parâmetros de `src/config.py`.

Saídas esperadas (a implementar):
    - Matriz esparsa `TF-IDF` finita (fit exclusivo no treino).
    - `input_ids` e `attention_mask` consistentes com `max_length`.
"""

# TODO: Construir vetorizador TF-IDF (fit estritamente no conjunto de treino).
# TODO: Construir pipeline de tokenização DistilBERT com truncamento explícito em max_length.
