# Padrões de Engenharia de ML e MLOps

Regras de ouro válidas para **todos os 5 subprojetos** do monorepo `ml-portfolio`. O objetivo é garantir rigor estatístico, ausência de vazamento de dados, reprodutibilidade entre Windows e Google Colab e rastreabilidade científica.

---

## 1. Regras Anti-Vazamento (Invioláveis)

1. **`fit` estrito dentro da dobra de treino:** toda operação que aprende estatísticas dos dados — imputação (simples ou condicional por grupo), normalização/escala, codificação categórica, `target encoding` (com suavização/regularização), seleção de atributos, extração supervisionada, `resampling` (`SMOTE`/undersampling) e calibração de temperatura — deve ser ajustada **exclusivamente** no conjunto de treino da dobra (ou em validação dedicada, no caso de *Temperature Scaling*), nunca tocando o conjunto de teste ou as demais dobras.
2. **Separação explícita treino / validação / teste:** o conjunto de teste (holdout oficial ou privado) é selado até a avaliação final. Validação cruzada (ou split estratificado/temporal/espacial/por falante, conforme o domínio) define as decisões de engenharia.
3. **Verificação automatizada:** todo subprojeto mantém `tests/test_no_leakage.py` para provar que estatísticas ajustadas no treino não se alteram ao transformar validação/teste.
4. **Riscos estruturais por modalidade:** checar sempre possíveis grupos latentes que geram vazamento (ordem temporal em transações, `speaker_id` em áudio, tiles geográficos vizinhos em imagens de satélite, notícias duplicadas em NLP).

## 2. Validação Cruzada e Disciplina Experimental

1. **CV fixa e compartilhada:** todas as fases/experimentos de um subprojeto usam **exatamente os mesmos índices de dobra** para que deltas de ablação sejam comparáveis.
2. **Alinhamento objetivo-métrica:** escolher função de perda e transformação de alvo coerentes com a métrica de negócio/competição (documentando vieses de inversão quando aplicável).
3. **Proibição de tuning guiado pelo Leaderboard:** o placar público de competições (ex.: Kaggle) serve apenas como *sanity check* esporádico — nunca para selecionar hiperparâmetros, features ou pesos de ensemble.
4. **Seeds globais propagadas:** definir uma seed global em `src/config.py` e propagá-la para NumPy, bibliotecas de ML, splits e PyTorch (documentando eventuais fontes de não determinismo em operações CUDA/GPU).

## 3. Pré-Processamento por Família de Modelo e Outliers

1. **Ramos separados por família:** compartilhar limpeza semântica e índices de CV entre todos os modelos, mas separar ramos de pré-processamento conforme o viés indutivo (ex.: escala/assimetria/one-hot para modelos lineares e redes neurais vs. tratamento apropriado para árvores/boosting).
2. **Política de outliers:** nunca excluir registros manualmente "no olho". Toda remoção, *clipping* ou winsorização deve ser testada como **hipótese controlada via CV** e registrada na ablação — mesmo se rejeitada.
3. **Hipóteses rejeitadas são patrimônio técnico:** toda alteração que piorou a CV ou não trouxe ganho justificável frente ao custo computacional deve permanecer documentada na tabela de ablação com a decisão `Rejeitada` e a justificativa.

## 4. Fronteira entre `notebooks/` e `src/`

- **`notebooks/`:** reservado exclusivamente para EDA, prototipagem visual, gráficos exploratórios e inspeção de resíduos/erros. Nenhuma métrica oficial ou submissão deve depender de células executadas fora de ordem.
- **`src/`:** fonte única de verdade para contratos de dados, engenharia de atributos, treino, avaliação, calibração e exportação.
- **`tests/`:** cobertura mínima obrigatória em três eixos, sempre operando sobre **pequenos DataFrames, arrays ou tensores sintéticos em memória** (sem depender de `kaggle.json`, download prévio de datasets, pesos pré-treinados ou montagem do Google Drive):
  - `test_data_contract.py` (esquema, colunas, tipos e faixas fisicamente válidas)
  - `test_pipeline_integrity.py` (ausência de `NaN`/`Inf`, preservação de linhas/IDs)
  - `test_no_leakage.py` (isolamento estatístico entre treino e validação/teste)
- **Execução limpa de testes e imports (sem colisão de `src/`):** como todos os subprojetos compartilham o nome de pacote `src/`, **nunca** execute `pytest` em processo único agregando múltiplos subprojetos na raiz. Entre sempre na raiz do subprojeto alvo (`Set-Location .\<subprojeto>` no Windows ou `cd <subprojeto>` no Colab), ative seu `.venv` e rode `python -m pytest tests` (e módulos via `python -m src.<modulo>`), usando imports absolutos `from src.<modulo> import ...` e proibindo `sys.path.append`/`sys.path.insert`.

## 5. Contrato Multiplataforma (Windows + Colab/Linux)

- Usar exclusivamente **`pathlib.Path`** para manipulação de caminhos — nunca strings com `\` ou `/` hardcoded.
- Resolver caminhos relativos a `PROJECT_ROOT` (raiz do subprojeto), permitindo override opcional via variáveis de ambiente `ML_DATA_DIR` e `ML_ARTIFACTS_DIR` (Google Drive no Colab).
- Manter arquivos `.py`, `.md`, `.toml`, `.yml`, `.json`, `.ipynb` e `.txt` com final de linha **LF** (garantido por `.gitattributes`).
- Manter um `.venv` isolado por subprojeto para evitar conflitos entre stacks tabulares leves e stacks pesados de áudio, visão e NLP.
