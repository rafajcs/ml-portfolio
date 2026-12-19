# Nível 5 — AG News NLP, Fine-Tuning Eficiente e Deploy (`05-ag-news-nlp-deploy`)

> **Status:** Scaffolding pronto. Nenhuma solução implementada e nenhuma métrica preenchida (`—`).

---

## 1. Problema, Domínio e Métrica Alvo

- **Plataforma / Dataset:** Hugging Face — *AG News* (~120 mil notícias de treino, ~7,6 mil de teste, **4 categorias**: `World`, `Sports`, `Business`, `Sci/Tech`).
- **Tarefa:** Classificação multiclasse de texto + comparação de eficiência de fine-tuning + empacotamento para deploy.
- **Métrica principal:** **F1-macro** (complementada por **tempo por época**, **consumo de memória de GPU [VRAM]** e **contagem de parâmetros treináveis**).
- **Ambiente alvo:** baseline linear em Windows CPU; fine-tuning de `DistilBERT` (*full* vs. **LoRA / `peft`**) na **GPU T4 do Google Colab**; deploy futuro em **Gradio / Hugging Face Spaces**.

---

## 2. Contrato de Dados e Riscos de Vazamento

Consulte [data/DATA.md](data/DATA.md) e [notebooks/colab_runner_guide.md](notebooks/colab_runner_guide.md).

- **Esquema esperado:** coluna de texto (`text`) não vazia e rótulo inteiro em `{0, 1, 2, 3}`.
- **Risco de duplicatas:** checar textos duplicados exatos ou quase-exatos entre treino e teste (vazamento silencioso em NLP).
- **Isolamento do vetorizador:** `TF-IDF` ajustado **estritamente** no conjunto de treino.
- **Tokenização contratual:** `max_length` fixo e registrado em `src/config.py`.

---

## 3. Arquitetura do Pipeline

Comparação obrigatória de custo-benefício antes de justificar o uso de Transformer:
1. **Baseline linear forte (CPU):** `TF-IDF` + `LinearSVM` ou `LogisticRegression`.
2. **`DistilBERT` — *Full Fine-Tuning*** (GPU T4 no Colab).
3. **`DistilBERT` — LoRA (`peft`)** (GPU T4 no Colab, comparando redução de VRAM e parâmetros treináveis).

### Módulos em `src/` e `deploy/` (apenas contratos/stubs)

- `src/config.py` — caminhos (`pathlib.Path`, `PROJECT_ROOT`, override `ML_DATA_DIR`/`ML_ARTIFACTS_DIR`), seed global, classes, `model_name`, `max_length` e hiperparâmetros LoRA.
- `src/data_contract.py` — esquema texto/rótulo, strings vazias, comprimento extremo e duplicatas entre splits.
- `src/features.py` — pipeline `TF-IDF` in-fold vs. tokenização `DistilBERT`.
- `src/train.py` — baseline linear vs. `DistilBERT` *full fine-tuning* vs. LoRA (`peft`), registrando F1-macro, tempo/época, pico de VRAM e parâmetros treináveis.
- `src/evaluate.py` — F1-macro, matriz de confusão e erros de alta confiança entre classes semanticamente próximas (`Business` vs. `Sci/Tech`).
- `deploy/app.py` — stub para interface Gradio / Hugging Face Spaces.
- `deploy/MODEL_CARD.md` — template seguindo o padrão oficial do Hugging Face Hub.

---

## 4. Tabela de Ablação

Tabela completa em [reports/ablation.md](reports/ablation.md).

| Experimento / Fase | Modelo / Método | Alteração Isolada | F1-macro | Tempo / Época | Memória GPU (VRAM) | Parâmetros Treináveis | Delta vs. Baseline | Decisão e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_tfidf_linear` | `TF-IDF` + `LinearSVM` / `LogReg` | Baseline linear forte | — | — | — (CPU) | — | — (ref.) | — |
| `exp_001_distilbert_full` | `DistilBERT` (*full fine-tuning*) | Ajuste completo de pesos | — | — | — | — | — | — |
| `exp_002_distilbert_lora` | `DistilBERT` + **LoRA (`peft`)** | Adaptadores de baixo posto | — | — | — | — | — | — |

---

## 5. Análise de Erros e Limitações de Generalização

Roteiro completo em [reports/error_analysis.md](reports/error_analysis.md).

- **Confusão entre classes limítrofes (ex.: `Business` vs. `Sci/Tech`):** —
- **Sensibilidade ao truncamento (`max_length`):** —
- **Limitações de domínio e viés temporal:** manchetes em inglês de um recorte histórico específico do AG News; não extrapola diretamente para outros idiomas, textos longos ou notícias contemporâneas.

---

## 6. Como Reproduzir (Windows PowerShell + Colab T4)

```powershell
# Ambiente local (Windows PowerShell)
Set-Location .\05-ag-news-nlp-deploy
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r .\requirements.txt

# Testes e execução futura (após implementação)
# python -m pytest tests
# python -m src.train
# python -m src.evaluate
```

Para executar *full fine-tuning* e LoRA na GPU T4 do Colab sem duplicar código, consulte [notebooks/colab_runner_guide.md](notebooks/colab_runner_guide.md).
