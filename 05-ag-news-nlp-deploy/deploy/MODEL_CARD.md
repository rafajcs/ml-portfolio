---
language: en
license: —
library_name: transformers
tags:
  - text-classification
  - ag-news
  - distilbert
  - lora
  - peft
datasets:
  - ag_news
metrics:
  - f1
---

# Model Card — AG News Classifier (`rafajcs`)

> Template seguindo o padrão do Hugging Face Hub. Preencher apenas após conclusão dos experimentos e registro em `../reports/ablation.md`.

## 1. Detalhes do Modelo

- **Desenvolvido por:** Rafael José Coelho Souza (`rafajcs`)
- **Arquitetura base:** `DistilBERT` (comparado contra baseline `TF-IDF` + `LinearSVM`/`LogisticRegression`)
- **Estratégia de ajuste:** — (`full fine-tuning` / `LoRA (peft)`)
- **Parâmetros treináveis / totais:** —
- **Idioma:** Inglês (`en`)
- **Repositório de código:** `ml-portfolio/05-ag-news-nlp-deploy`

## 2. Usos Previstos e Fora de Escopo

- **Uso previsto:** classificação didática/portfólio de notícias curtas em inglês em 4 categorias (`World`, `Sports`, `Business`, `Sci/Tech`).
- **Fora de escopo:** decisões editoriais/financeiras críticas, outros idiomas ou textos longos fora do domínio de notícias do dataset AG News.

## 3. Dados de Treinamento e Avaliação

- **Dataset:** *AG News* (Hugging Face) — ~120 mil exemplos de treino, 4 classes.
- **Pré-processamento / tokenização:** — (`max_length`: —).

## 4. Resultados de Avaliação

| Modelo | F1-macro | Tempo / Época | Memória GPU (VRAM) | Parâmetros Treináveis |
| :--- | :--- | :--- | :--- | :--- |
| `TF-IDF` + `LinearSVM`/`LogReg` | — | — | — | — |
| `DistilBERT` (*full fine-tuning*) | — | — | — | — |
| `DistilBERT` + LoRA (`peft`) | — | — | — | — |

## 5. Viés, Riscos e Limitações

- Dataset histórico de notícias em inglês com possíveis vieses de cobertura jornalística e *topic drift*.
- Ambiguidade temática intrínseca entre categorias (especialmente `Business` vs. `Sci/Tech`).

## 6. Pegada Computacional

- **Hardware utilizado:** — (Windows CPU / Google Colab GPU T4)
- **Tempo total de treino:** —
- **Pico de VRAM:** —
