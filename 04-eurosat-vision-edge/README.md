# Nível 4 — EuroSAT Vision, Calibração e Edge AI (`04-eurosat-vision-edge`)

> **Status:** Scaffolding pronto. Nenhuma solução implementada e nenhuma métrica preenchida (`—`).

---

## 1. Problema, Domínio e Métrica Alvo

- **Plataforma / Dataset:** Hugging Face / Kaggle — *EuroSAT* (imagens de satélite Sentinel-2 **$64 \times 64$**, ~27 mil amostras, **10 classes** de uso e cobertura do solo).
- **Modalidade base:** imagens **RGB** (3 canais).
- **Nota de extensão futura:** variante multiespectral de **13 bandas** (Sentinel-2 GeoTIFF), permitindo explorar índices espectrais adicionais (ex.: NDVI) sem alterar a espinha dorsal do repositório.
- **Métricas principais:** acurácia / F1-macro, **ECE** (*Expected Calibration Error*), curva de confiabilidade e trade-offs de quantização **FP32 vs. INT8** (tamanho, latência, acurácia e calibração).
- **Ambiente alvo:** desenvolvimento/testes no Windows CPU; treino dos backbones e ViT na **GPU T4 do Google Colab**.

---

## 2. Contrato de Dados e Riscos de Vazamento

Consulte [data/DATA.md](data/DATA.md) e [notebooks/colab_runner_guide.md](notebooks/colab_runner_guide.md).

- **Esquema esperado:** imagens $64 \times 64 \times 3$ (RGB), faixas de pixel válidas e 10 rótulos oficiais.
- **Split estratificado obrigatório** preservando proporção das 10 classes.
- **Risco de vazamento espacial/geográfico:** tiles Sentinel-2 vizinhos ou provenientes da mesma região podem apresentar correlação espacial alta; caso tiles próximos caiam em treino e teste, a métrica de validação fica otimista. Registrar e inspecionar esse risco ao auditar erros.
- **Augmentation e normalização:** *data augmentation* aplicada **apenas** no treino; estatísticas de normalização e parâmetro de *Temperature Scaling* ajustados sem tocar o conjunto de teste.

---

## 3. Arquitetura do Pipeline

Comparação entre três famílias de visão computacional (via `timm` / `transformers` quando pré-treinadas):
1. **CNN simples do zero** (baseline leve sem pré-treino).
2. **Backbone convolucional eficiente** (`MobileNetV3` ou `ConvNeXt`).
3. **Vision Transformer (`ViT`)** (GPU T4 no Colab).

### Módulos em `src/` (apenas contratos/stubs)

- `src/config.py` — caminhos (`pathlib.Path`, `PROJECT_ROOT`, override `ML_DATA_DIR`/`ML_ARTIFACTS_DIR`), seed global, classes e variante (`rgb` base; flag futura `ms13`).
- `src/data_contract.py` — validação de dimensões ($64 \times 64 \times 3$), faixas de pixel, 10 classes e checagem de duplicatas/risco espacial.
- `src/features.py` — transformações e *augmentations* estritamente separadas entre treino e validação/teste.
- `src/train.py` — treino e comparação CNN do zero vs. `MobileNetV3`/`ConvNeXt` vs. `ViT`.
- `src/evaluate.py` — acurácia, F1-macro, matriz de confusão e insumos de erro por classe.
- `src/calibration.py` — avaliação de **ECE**, curva de confiabilidade e ***Temperature Scaling*** (ajustado exclusivamente em validação).
- `src/export.py` — comparação **FP32 vs. quantização INT8** em tamanho, latência, acurácia e calibração (ECE).

---

## 4. Tabela de Ablação

Tabelas completas em [reports/ablation.md](reports/ablation.md) e [reports/calibration_and_edge_benchmark.md](reports/calibration_and_edge_benchmark.md).

| Experimento / Fase | Hipótese Testada | Alteração Isolada | Acurácia / F1-macro | ECE (Pré → Pós Temp. Scaling) | Tempo de Treino | Decisão e Justificativa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp_000_cnn_scratch` | Baseline convolucional | CNN simples do zero | — | — | — | — |
| `exp_001_mobilenetv3_convnext` | Transfer learning eficiente | `MobileNetV3` / `ConvNeXt` | — | — | — | — |
| `exp_002_vit` | Viés global de atenção | `ViT` (`timm`/`transformers`) | — | — | — | — |

---

## 5. Análise de Erros e Limitações de Generalização

Roteiro completo em [reports/error_analysis.md](reports/error_analysis.md).

- **Classes mais confundidas (ex.: cobertura vegetal / urbana):** —
- **Calibração e confiança excessiva em erros:** —
- **Limitações de domínio e vazamento espacial:** cobertura geográfica concentrada na Europa, resolução de 10 m/pixel ($64 \times 64$) e risco de tiles vizinhos compartilharem contexto visual entre splits.

---

## 6. Como Reproduzir (Windows PowerShell + Colab T4)

```powershell
# Ambiente local (Windows PowerShell)
Set-Location .\04-eurosat-vision-edge
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r .\requirements.txt

# Testes e execução futura (após implementação)
# python -m pytest tests
# python -m src.train
# python -m src.evaluate
# python -m src.calibration
# python -m src.export
```

Para treinar `MobileNetV3`/`ConvNeXt` e `ViT` na GPU T4 do Colab sem duplicar código, consulte [notebooks/colab_runner_guide.md](notebooks/colab_runner_guide.md).
