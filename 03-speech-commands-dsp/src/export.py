"""Exportação (`ONNX` / `TFLite`) e benchmark em CPU — Nível 3 (`03-speech-commands-dsp`).

Responsabilidade
----------------
Exportar o modelo selecionado para formato de inferência eficiente (`ONNX` ou
`TFLite`) e executar benchmark reproduzível de engenharia de inferência.

Contrato de entrada/saída esperado
----------------------------------
Entradas:
    - Checkpoint treinado em `ML_ARTIFACTS_DIR` e lote representativo de entrada.
    - Formato alvo (`onnx` ou `tflite`).

Saídas esperadas (a implementar):
    - Artefato exportado em `ML_ARTIFACTS_DIR` (gitignorado).
    - Métricas para `reports/inference_benchmark.md`:
        * tamanho do arquivo (KB/MB),
        * latência na CPU (média e p95 em ms, após warmup),
        * acurácia / F1-macro pré e pós-exportação e delta numérico.
"""

# TODO: Implementar exportação do modelo (ONNX ou TFLite) com validação de paridade numérica.
# TODO: Medir tamanho do arquivo gerado (KB/MB).
# TODO: Executar benchmark de latência na CPU (com warmup e múltiplas iterações).
# TODO: Comparar acurácia e F1-macro pré vs. pós-exportação para calcular o delta.
