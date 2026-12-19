"""Stub multiplataforma de automação de tarefas para o monorepo `ml-portfolio`.

Substitui o uso de `Makefile` (GNU Make) por uma interface Python executável de
forma idêntica em **Windows nativo (PowerShell)** e **Linux (Google Colab / CI)**.

Responsabilidade
----------------
Orquestrar comandos padronizados por subprojeto usando apenas a biblioteca padrão
do Python (`pathlib`, `subprocess`, `argparse`), sem depender de shell POSIX.

Contrato de entrada/saída esperado
----------------------------------
Entrada (CLI):
    `python tasks.py <comando> [projeto] [opções]`

Comandos previstos:
    - `setup <projeto>`: cria `.venv` isolado dentro do subprojeto e instala
      `<projeto>/requirements.txt` (usando `Scripts/python.exe` no Windows ou
      `bin/python` no Linux).
    - `lint [projeto]`: executa `ruff check` respeitando `pyproject.toml` da raiz.
    - `format [projeto]`: executa `ruff format` garantindo final de linha LF.
    - `test [projeto]`: executa `<venv_python> -m pytest tests` em subprocesso
      isolado com `cwd = REPO_ROOT / <projeto>` (ou um subprocesso separado por
      subprojeto quando omitido), evitando colisão de `src/` em `sys.modules` e
      dispensando qualquer ajuste manual de `sys.path`.
    - `check-contract <projeto>`: executa `<venv_python> -m pytest tests/test_data_contract.py
      tests/test_no_leakage.py` em subprocesso isolado com `cwd = REPO_ROOT / <projeto>`.
    - `clean-cache`: remove `__pycache__`, `.pytest_cache` e `.ruff_cache` sem
      tocar em `data/`, `artifacts/` ou `experiments/runs/`.

Saída esperada:
    Código de retorno `0` em sucesso; código diferente de `0` em falha de
    validação, lint, teste ou ambiente ausente.

Restrições multiplataforma
--------------------------
- Resolver todos os caminhos via `pathlib.Path` a partir de `REPO_ROOT`.
- Nunca usar barras hardcoded (`\\` ou `/`) nem comandos POSIX (`rm -rf`, `grep`).
- Respeitar variáveis de ambiente `ML_DATA_DIR` e `ML_ARTIFACTS_DIR` quando
  definidas (ex.: execução no Google Colab com Google Drive montado).
"""

# TODO: Resolver REPO_ROOT via Path(__file__).resolve().parent e mapear subprojetos válidos.
# TODO: Implementar helper multiplataforma para localizar o interpretador do
#       .venv de cada subprojeto.
# TODO: Implementar CLI (argparse) com subcomandos: setup, lint, format, test,
#       check-contract, clean-cache.
# TODO: Garantir que `test` e `check-contract` rodem sempre em subprocesso
#       isolado com cwd=REPO_ROOT/<projeto> e `-m pytest`.
# TODO: Garantir que `setup` alerte sobre pacotes exclusivos de Windows,
#       transitivos desnecessários e wheels nvidia-*.
# TODO: Garantir códigos de saída claros e logs legíveis no PowerShell e no terminal do Colab.
