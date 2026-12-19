# Dados — Nível 1: Ames Housing Regression

> **Regra:** nunca versione arquivos de `data/raw/`, `data/interim/` ou `data/processed/` no Git (protegido pelo `.gitignore` na raiz).

## Origem e Metadados

- **Plataforma:** Kaggle — *House Prices – Advanced Regression Techniques*
- **Competição:** `house-prices-advanced-regression-techniques`
- **Licença / Termos:** regras oficiais da competição no Kaggle (é necessário aceitar os termos na página antes do download via CLI).
- **Tamanho aproximado:** < 1 MB descompactado (CSV leves + dicionário em texto).
- **Volume:** ~1.460 linhas em `train.csv`, ~1.459 linhas em `test.csv`, ~79 atributos heterogêneos (Ames/Iowa, vendas 2006–2010).
- **Arquivos esperados em `data/raw/`:**
  - `train.csv`
  - `test.csv`
  - `data_description.txt` (**leitura integral obrigatória na Fase 0**)
  - `sample_submission.csv`

## Como Obter via Kaggle CLI (Windows PowerShell)

1. Configure suas credenciais locais (`kaggle.json`) **fora do repositório** (em `%USERPROFILE%\.kaggle\kaggle.json`). **Nunca** copie `kaggle.json` para dentro de `ml-portfolio`.
2. Aceite as regras da competição no navegador.
3. No PowerShell, dentro de `01-ames-housing-regression/` com o `.venv` ativado:

```powershell
kaggle competitions download -c house-prices-advanced-regression-techniques -p .\data\raw
Expand-Archive -Path .\data\raw\house-prices-advanced-regression-techniques.zip -DestinationPath .\data\raw -Force
```

## Espelhamento Opcional no Google Drive (Backup / Colab)

Embora o dataset seja leve e rode localmente em CPU no Windows, caso queira espelhar para backup ou uso no Colab:

- Caminho sugerido no Drive: `MyDrive/ml-portfolio/01-ames-housing-regression/data/`
- Variável de ambiente para override em `src/config.py`: `ML_DATA_DIR`

## Organização das Subpastas

- `raw/`: dados originais imutáveis baixados do Kaggle.
- `interim/`: saídas intermediárias após checagem de contrato / limpeza semântica.
- `processed/`: representações prontas para experimentos (nunca ajustar estatísticas sobre teste).
