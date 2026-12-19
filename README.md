# ml-portfolio — Rafael José Coelho Souza (`rafajcs`)

Monorepo de portfólio de **Machine Learning e MLOps** estruturado como uma trilha progressiva em **5 níveis** (Kaggle e Hugging Face), desenvolvido localmente em **Windows nativo (PowerShell + Python)** com **Google Colab (GPU T4) + Google Drive** como ambiente complementar para treinos pesados e backup de artefatos.

> [!NOTE]
> Este repositório contém atualmente **apenas o scaffolding** (estrutura de diretórios, contratos de módulos em docstrings, templates de documentação e configuração de governança). Nenhuma solução foi implementada e nenhuma métrica foi preenchida (`—`).

Cada subprojeto é autossuficiente (possui seu próprio `.venv`, `requirements.txt`, `src/`, `tests/`, `data/DATA.md`, `experiments/` e `reports/`) para poder ser futuramente promovido a repositório independente no GitHub (ex.: via `git subtree split`). Consulte [docs/promote_to_repo.md](docs/promote_to_repo.md).

---

## Trilha Progressiva (5 Níveis)

| Nível | Subprojeto | Modalidade / Tarefa | Dataset (Plataforma) | Métrica Principal | Ambiente Alvo | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [01-ames-housing-regression/](01-ames-housing-regression/README.md) | Tabular — Regressão | *House Prices* (Kaggle) | RMSLE (RMSE em $\ln(1+y)$) | Windows CPU | Scaffolding pronto — pronto para Fase 0 |
| 2 | [02-credit-card-fraud/](02-credit-card-fraud/README.md) | Tabular — Desbalanceamento Severo | *Credit Card Fraud Detection* (Kaggle) | PR-AUC + limiar (FN/FP) | Windows CPU | Scaffolding pronto |
| 3 | [03-speech-commands-dsp/](03-speech-commands-dsp/README.md) | Áudio / DSP 1D → 2D + Edge | *Speech Commands* (Hugging Face) | F1-macro + latência CPU | Windows CPU + Colab T4 | Scaffolding pronto |
| 4 | [04-eurosat-vision-edge/](04-eurosat-vision-edge/README.md) | Visão Moderna, Calibração e Quantização | *EuroSAT* (HF / Kaggle) | Acurácia / F1 + ECE | Windows CPU + Colab T4 | Scaffolding pronto |
| 5 | [05-ag-news-nlp-deploy/](05-ag-news-nlp-deploy/README.md) | NLP, Fine-Tuning Eficiente (LoRA) e Deploy | *AG News* (Hugging Face) | F1-macro + VRAM / params | Windows CPU + Colab T4 | Scaffolding pronto |

---

## Documentação Transversal (`docs/`)

- [Padrões de Engenharia](docs/engineering_standards.md) — regras de ouro anti-vazamento, CV, seeds, políticas de outliers e `pathlib.Path`.
- [Fluxo Windows + Colab + Backup](docs/colab_and_backup_workflow.md) — divisão GitHub vs. Google Drive, uso de `ML_DATA_DIR`/`ML_ARTIFACTS_DIR` e checklist de dependências.
- [Template de Tabela de Ablação](docs/ablation_template.md) — formato padrão de comparação controlada e hipóteses rejeitadas.
- [Template de Análise de Erros](docs/error_analysis_template.md) — roteiro de auditoria qualitativa e limites de domínio.
- [Template de Log de Experimentos](docs/experiment_log_template.md) — metadados de reprodutibilidade por rodada.
- [Promover Subprojeto para Repositório Próprio](docs/promote_to_repo.md) — checklist com `git subtree split`.

---

## Setup Local no Windows (PowerShell + `.venv` Isolado)

Não misture dependências tabulares leves com stacks pesados de áudio, visão ou NLP. Crie **um ambiente virtual isolado por subprojeto**:

```powershell
# A partir da raiz do monorepo (exemplo: Nível 1)
Set-Location .\01-ames-housing-regression

# Criar ambiente virtual isolado
py -3.11 -m venv .venv

# Ativar no PowerShell
.\.venv\Scripts\Activate.ps1

# Atualizar pip e instalar dependências após revisar o requirements.txt do nível
python -m pip install --upgrade pip
pip install -r .\requirements.txt

# Validar lint/testes de forma isolada por subprojeto (sem misturar `src/` entre níveis)
python -m pytest tests
```

> Caso o PowerShell bloqueie a execução do script de ativação na primeira vez, execute no seu usuário:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### Uso Complementar do Google Colab (GPU T4) e Drive

- O **GitHub** é a fonte única de verdade para código (`src/`), testes (`tests/`), documentação (`docs/`, `reports/`) e logs leves.
- O **Google Drive** armazena apenas itens ignorados pelo Git (`data/`, `artifacts/`, `experiments/runs/`, checkpoints e OOF grandes).
- No Colab, clone o repositório, monte o Drive, defina `ML_DATA_DIR` e `ML_ARTIFACTS_DIR` e invoque os módulos de `src/` sem duplicar lógica em notebooks. Veja [docs/colab_and_backup_workflow.md](docs/colab_and_backup_workflow.md).

---

## Contrato Multiplataforma e Qualidade

- **Caminhos:** todos os módulos usam `pathlib.Path` com resolução relativa a `PROJECT_ROOT` (nunca `\` ou `/` hardcoded).
- **Finais de linha:** `.gitattributes` força `LF` para `.py`, `.md`, `.toml`, `.yml`, `.json`, `.ipynb` e `.txt`; `CRLF` apenas para `.ps1`, `.bat` e `.cmd`.
- **Automação:** [tasks.py](tasks.py) (stub) substitui `Makefile` no Windows e no Linux.
- **Qualidade e execução sem colisão de `src/`:** [pyproject.toml](pyproject.toml) centraliza as regras de `ruff` (incluindo `PTH`) e `pytest` (`--import-mode=importlib`). Como todos os subprojetos expõem seu próprio pacote `src/`, **nunca** rode um único processo `pytest` agregando vários níveis na raiz: entre sempre na pasta do subprojeto (`Set-Location .\<subprojeto>` no Windows ou `cd <subprojeto>` no Colab), ative o `.venv` correspondente e execute `python -m pytest tests` e `python -m src.<modulo>`, usando imports absolutos `from src.<modulo> import ...` sem gambiarras de `sys.path`.
- **Segredos e dados:** nunca commitar `data/raw|interim|processed`, `artifacts/`, `experiments/runs/`, modelos serializados, `.env`, `kaggle.json` ou tokens do Hugging Face (protegidos por `.gitignore`).
