# Notebooks — Nível 1 (`01-ames-housing-regression`)

Diretório reservado **estritamente** para EDA, leitura visual do dicionário oficial, gráficos exploratórios e inspeção de resíduos/SHAP.

- Nenhuma lógica oficial de pré-processamento, engenharia de atributos, treino ou geração de submissão deve ficar presa em células fora de ordem.
- Todo código oficial reside em `../src/`.

## Subpastas por Fase

- `fase_00_eda_contrato/` — exploração inicial, auditoria do `data_description.txt`, nulos estruturais, assimetria, colinearidade e categorias exclusivas do teste.
- `fase_01_baseline_end_to_end/` — inspeção visual rápida da distribuição de $z = \ln(1 + y)$ e do baseline `Ridge`.
- `fase_02_feature_engineering/` — verificação exploratória de atributos candidatos de domínio imobiliário.
- `fase_03_model_families/` — comparação gráfica dos erros por família de modelo.
- `fase_04_tuning_ensembling/` — matriz visual de correlação dos resíduos OOF e diagnósticos de busca `Optuna`.
- `fase_05_auditoria_shap/` — gráficos SHAP globais/locais e inspeção qualitativa dos piores resíduos.
