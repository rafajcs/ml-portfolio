# Checklist: Promover Subprojeto para Repositório Independente

O monorepo `ml-portfolio` foi estruturado para que qualquer subprojeto amadurecido possa ser extraído com seu histórico de commits para um repositório próprio no GitHub (ex.: `github.com/rafajcs/<nome-do-projeto>`).

---

## 1. Pré-requisitos antes da Extração

- [ ] Subprojeto com pipeline completo em `src/`, testes passando (`python -m pytest tests` dentro do subprojeto) e lint limpo (`ruff`).
- [ ] `README.md`, `reports/ablation.md`, `reports/error_analysis.md` e `data/DATA.md` atualizados e sem referências quebradas.
- [ ] Nenhum dado bruto, checkpoint, modelo serializado ou segredo no histórico do subprojeto (revisar `.gitignore`).
- [ ] Conferir se referências a `docs/` da raiz precisam ser copiadas ou trocadas por links absolutos para `ml-portfolio`.

## 2. Extração com `git subtree split` (PowerShell)

```powershell
# A partir da raiz do monorepo (com working tree limpa)
git status

# Substitua <subprojeto> pelo nome da pasta (ex.: 01-ames-housing-regression)
$subprojeto = "<subprojeto>"
$branch = "promote/$subprojeto"

git subtree split --prefix="$subprojeto" -b $branch

# Em seguida, criar o repositório destino vazio no GitHub e enviar a branch:
# git push https://github.com/rafajcs/<repo-destino>.git "${branch}:main"
```

## 3. Pós-extração no Novo Repositório

- [ ] Copiar `.gitignore`, `.gitattributes` e ajustar `pyproject.toml` (no repositório independente, opcionalmente adicionar `testpaths = ["tests"]` em `[tool.pytest.ini_options]`).
- [ ] Copiar/adaptar documentos relevantes de `docs/` (ou linkar para o monorepo).
- [ ] Revisar `src/config.py` e `README.md` confirmando que `PROJECT_ROOT`, `ML_DATA_DIR` e `ML_ARTIFACTS_DIR` funcionam na nova raiz.
- [ ] Configurar `tasks.py` enxuto ou comandos de reprodução no `README.md` do repo independente.
- [ ] Adicionar tag de release inicial (ex.: `v1.0.0`).

## 4. Atualização no Monorepo `ml-portfolio`

- [ ] Atualizar o status e o link do subprojeto no `README.md` raiz apontando para o novo repositório.
- [ ] Decidir entre manter o subprojeto como snapshot de referência no monorepo ou removê-lo deixando apenas o link externo.
