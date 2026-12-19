# Análise de Erros — Nível 4: EuroSAT Vision & Edge

Baseado em [../../docs/error_analysis_template.md](../../docs/error_analysis_template.md).

## 1. Resumo Quantitativo

- **Modelo / Run ID:** —
- **Acurácia / F1-macro:** —
- **ECE pré e pós *Temperature Scaling*:** —

## 2. Erros por Classe e Confiança

| Classe | N Imagens | F1 | Principais Confusões | Confiança Média nos Erros |
| :--- | :--- | :--- | :--- | :--- |
| — | — | — | — | — |

## 3. Limitações de Domínio e Risco Espacial

- **Risco de vazamento espacial/geográfico:** tiles Sentinel-2 vizinhos podem compartilhar textura/contexto se não forem agrupados geograficamente no split.
- **Generalização geográfica:** cenas coletadas na Europa; cobertura fora desse domínio requer revalidação.
- **Extensão futura (13 bandas):** bandas espectrais fora do RGB podem separar classes de vegetação/solo confundíveis em RGB.
