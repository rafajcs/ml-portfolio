# Fluxo Operacional: Windows + GitHub + Google Colab (GPU T4) + Drive

Guia padrão para desenvolver localmente no **Windows nativo (PowerShell + Python)** e delegar treinos pesados de áudio, visão e NLP ao **Google Colab (GPU T4)** usando o **Google Drive** apenas para backup e persistência de arquivos ignorados pelo Git.

---

## 1. Divisão de Responsabilidades (Fonte Única de Verdade)

| Camada | O que armazena | Regra |
| :--- | :--- | :--- |
| **GitHub** (repo `ml-portfolio`) | Código (`src/`), testes (`tests/`), `docs/`, `reports/` (Markdown e figuras leves), `experiments/experiment_log.md`, `requirements.txt`, `README.md` | **Única fonte de verdade** para código e documentação |
| **Windows Local** (PowerShell + `.venv`) | Desenvolvimento, EDA, testes, subprojetos tabulares (Níveis 1 e 2) e depuração de contratos | Um `.venv` isolado por subprojeto |
| **Google Colab** (GPU T4) | Execução de módulos `.py` de `src/` que exigem GPU (Níveis 3, 4 e 5) | Nunca duplicar lógica de treino dentro de células do notebook |
| **Google Drive** | Dados brutos/processados (`data/`), `artifacts/`, checkpoints, modelos serializados e previsões OOF pesadas (`experiments/runs/`) | Espelha a estrutura dos subprojetos via `ML_DATA_DIR` e `ML_ARTIFACTS_DIR` |

---

## 2. Variáveis de Ambiente Padronizadas

Todos os `src/config.py` do monorepo seguem o mesmo contrato de override:

- `ML_DATA_DIR`: caminho raiz opcional para os dados do subprojeto (substitui `<PROJECT_ROOT>/data`).
- `ML_ARTIFACTS_DIR`: caminho raiz opcional para checkpoints, modelos, previsões OOF grandes e logs pesados (substitui `<PROJECT_ROOT>/artifacts` e `<PROJECT_ROOT>/experiments/runs`).

Quando essas variáveis **não** estiverem definidas (execução local padrão no Windows), os caminhos são resolvidos localmente a partir de `PROJECT_ROOT`.

---

## 3. Passo a Passo no Google Colab (Sem Código Duplicado)

1. **Montar o Google Drive** (exemplo de estrutura sugerida no Drive: `MyDrive/ml-portfolio/<subprojeto>/{data,artifacts}`).
2. **Clonar (ou atualizar) o repositório do GitHub** no ambiente efêmero do Colab (`/content/ml-portfolio`).
3. **Configurar as variáveis de ambiente** na sessão apontando para o Drive:
   - `ML_DATA_DIR=/content/drive/MyDrive/ml-portfolio/<subprojeto>/data`
   - `ML_ARTIFACTS_DIR=/content/drive/MyDrive/ml-portfolio/<subprojeto>/artifacts`
4. **Instalar apenas as dependências necessárias** do `requirements.txt` do subprojeto (preservando `torch`/CUDA pré-instalados no Colab quando compatível).
5. **Executar os scripts de `src/`** via linha de comando (`python -m src.train ...`, `python -m src.evaluate ...`, etc.) a partir da pasta do subprojeto.
6. **Registrar os resultados** localmente no `reports/ablation.md` e `experiments/experiment_log.md` (commitados no GitHub via PR/push ou baixados do Drive) — nunca manter métricas oficiais apenas no output volátil do Colab.

---

## 4. Checklist de Higiene de Dependências (Windows → Colab)

Mantenha separação estrita entre:

- **`requirements.txt` (curado manualmente):** lista **apenas dependências diretas** e portáveis entre Windows e Colab (sem versões travadas inventadas). **Nunca** sobrescreva este arquivo com `pip freeze`.
- **Lock file de ambiente (opcional e separado):** se precisar congelar a árvore transitiva exata para reprodução em um SO específico, grave em arquivo separado (ex.: `requirements-lock.windows.txt` ou `requirements-lock.colab.txt`), nunca misturado ao `requirements.txt` curado.

Antes de usar o `requirements.txt` de um subprojeto no Colab (Linux), confira:

- [ ] **Nunca** fazer `pip freeze > requirements.txt` cego a partir do Windows ou do Colab.
- [ ] Evitar **pacotes exclusivos do Windows**: `pywin32`, `pywinpty`, `wmi`, `comtypes`, `pyreadline3`.
- [ ] Evitar **dependências transitivas desnecessárias** não importadas diretamente pelo projeto (ex.: `colorama`, frequentemente puxada indiretamente no Windows).
- [ ] Evitar **wheels específicos de GPU/CUDA vindos do Colab**: pacotes `nvidia-*` (ex.: `nvidia-cublas-cu12`, `nvidia-cudnn-cu12`) que quebram a instalação no Windows local.
- [ ] Não sobrescrever inadvertidamente wheels CUDA/cuDNN já pré-instalados no Colab (ex.: conferir versão de `torch`, `torchvision`, `torchaudio` antes de forçar reinstalação).
- [ ] Separar dependências de desenvolvimento/qualidade (`ruff`, `pytest`, `jupyterlab`) quando quiser uma instalação enxuta na GPU.
- [ ] Confirmar que `requirements.txt` está em **UTF-8 sem BOM** e final de linha **LF**.
- [ ] Nunca subir `kaggle.json`, `.env` ou tokens do Hugging Face para o repositório ou para pastas compartilhadas; usar **Colab Secrets** ou variáveis de ambiente da sessão.

---

## 5. Política de Backup no Drive

- Subprojetos **tabulares leves** (Níveis 1 e 2): execução local em CPU no Windows; opcionalmente copiar `experiments/runs/` e submissões finais para `MyDrive/ml-portfolio/<subprojeto>/` como backup.
- Subprojetos **de áudio, visão e NLP** (Níveis 3, 4 e 5): manter dataset extraído/compactado no Drive (para evitar downloads repetidos a cada sessão do Colab), salvar checkpoints por época e exportar artefatos finais (`ONNX`, `TFLite`, adaptadores LoRA) diretamente em `ML_ARTIFACTS_DIR`.
- Em caso de desconexão do Colab, retomar a partir do último checkpoint salvo em `ML_ARTIFACTS_DIR`, mantendo a mesma seed e partição CV.
