# Análise de Erros — Nível 5: AG News NLP & Deploy

Baseado em [../../docs/error_analysis_template.md](../../docs/error_analysis_template.md).

## 1. Resumo Quantitativo

- **Modelo / Run ID:** —
- **F1-macro:** —
- **Diferença `DistilBERT` vs. baseline linear (`TF-IDF`):** —

## 2. Erros Entre Classes Próximas e Alta Confiança

| Classe Real | Classe Predita | N Ocorrências | Exemplos / Padrão Léxico | Notas |
| :--- | :--- | :--- | :--- | :--- |
| `Business` | `Sci/Tech` | — | — | Fronteira temática (empresas de tecnologia) |
| `Sci/Tech` | `Business` | — | — | — |
| — | — | — | — | — |

## 3. Limitações de Domínio e Generalização

- Recorte histórico de notícias em inglês (possível *temporal/topic shift* para vocabulário atual).
- Truncamento em `max_length` pode descartar contexto em textos mais longos.
- Custo de inferência/VRAM deve ser sempre ponderado contra o ganho sobre o baseline linear.
