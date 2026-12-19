# Fase 0 — Auditoria do Dicionário Oficial e Contrato de Dados (`Ames Housing`)

Template pronto para preenchimento manual durante a leitura integral de `data/raw/data_description.txt` e a EDA inicial em `notebooks/fase_00_eda_contrato/`.

---

## 1. Resumo Geral do Dataset

- **Linhas / colunas em `train.csv`:** —
- **Linhas / colunas em `test.csv`:** —
- **Coluna de ID:** `Id` (checar unicidade e ausência de sobreposição: —)
- **Alvo:** `SalePrice` (assimetria em $y$: —; assimetria em $z=\ln(1+y)$: —)
- **Janela temporal (`YrSold` / `MoSold`):** —

## 2. Classificação Semântica das ~79 Variáveis

| Coluna | Tipo Bruto | Classificação Semântica (`contínua` / `discreta_codigo` / `ordinal` / `nominal`) | Hierarquia Ordinal (se aplicável) | Faixa / Domínio Esperado | Observações do Dicionário |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MSSubClass` | — | `discreta_codigo` | — | — | — |
| — | — | — | — | — | — |

## 3. Nulos Estruturais vs. Faltantes Reais

| Coluna | N Nulos (Treino) | N Nulos (Teste) | Natureza (`estrutural` / `real`) | Significado de `NA` no Dicionário | Estratégia Candidata (validar in-fold) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| — | — | — | — | — | — |

## 4. Assimetria e Colinearidade (Pearson / Spearman)

- **Variáveis contínuas com alta assimetria:** —
- **Pares com alta colinearidade (Pearson):** —
- **Pares com alta correlação monotônica (Spearman):** —
- **Maiores correlações com $z = \ln(1 + \text{SalePrice})$:** —

## 5. Categorias Exclusivas no Teste e Drift Treino vs. Teste

| Coluna | Categorias Presentes Apenas no Teste | Deslocamento Notável (Treino vs. Teste) | Ação Contratual |
| :--- | :--- | :--- | :--- |
| — | — | — | — |

## 6. Candidatos a Outliers (Apenas Registro — Não Excluir "no Olho")

| `Id` | Variável / Padrão Observado | Observação de Domínio | Hipótese para Testar via CV na Fase 2 |
| :--- | :--- | :--- | :--- |
| — | — | — | — |

## 7. Definição da Validação Cruzada Fixa (Saída da Fase 0)

- **Estratégia:** K-Fold estratificado por quantis de $z = \ln(1 + y)$
- **Número de dobras (5 ou 10):** —
- **Seed global:** —
- **Número de quantis (bins):** —
