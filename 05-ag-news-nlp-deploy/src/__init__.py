"""Pacote fonte do Nível 5 (`05-ag-news-nlp-deploy`).

Contrato global:
    - Todos os caminhos usam `pathlib.Path` relativos a `PROJECT_ROOT`.
    - Comparar obrigatoriamente o baseline linear (`TF-IDF`) contra `DistilBERT`
      (*full fine-tuning* e **LoRA / `peft`**).
"""

# TODO: Expor interfaces estáveis quando os módulos forem implementados.
