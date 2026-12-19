# Calibração e Benchmark Edge (FP32 vs. INT8) — Nível 4 (`04-eurosat-vision-edge`)

## 1. Calibração de Probabilidades (`ECE` e *Temperature Scaling*)

- **Conjunto usado para ajustar a temperatura ($T$):** validação (nunca o conjunto de teste).
- **Número de bins para cálculo de ECE:** —

| Modelo | Temperatura ($T$) | ECE Pré-Calibração | ECE Pós-Calibração | Delta ECE | Curva de Confiabilidade (`reports/figures/`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CNN do zero | — | — | — | — | — |
| `MobileNetV3` / `ConvNeXt` | — | — | — | — | — |
| `ViT` | — | — | — | — | — |

## 2. Comparação de Quantização: FP32 vs. INT8

- **Hardware de benchmark (CPU/Edge):** —
- **Runtime / método de quantização (ex.: ONNX dinâmico/estático):** —

| Modelo / Precisão | Tamanho (MB) | Latência Média (ms) | Latência p95 (ms) | Acurácia / F1-macro | ECE | Delta vs. FP32 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `FP32` | — | — | — | — | — | — (ref.) |
| `INT8` | — | — | — | — | — | — |
