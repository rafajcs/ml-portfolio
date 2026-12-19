# Dados — Nível 2: Credit Card Fraud Detection

> **Regra:** nunca versione arquivos de `data/raw/`, `data/interim/` ou `data/processed/` no Git.

## Origem e Metadados

- **Plataforma:** Kaggle — *Credit Card Fraud Detection* (`mlg-ulb/creditcardfraud`)
- **Licença / Termos:** DbCL v1.0 (verificar página oficial do dataset no Kaggle).
- **Tamanho aproximado:** ~150 MB CSV descompactado (~66 MB compactado).
- **Volume:** ~284.807 transações (~0,17% classe positiva / fraude).
- **Colunas:** `Time`, `V1`–`V28` (componentes PCA anonimizadas), `Amount`, `Class`.

## Como Obter via Kaggle CLI (Windows PowerShell)

```powershell
# Credenciais em %USERPROFILE%\.kaggle\kaggle.json (nunca dentro do repositório)
kaggle datasets download -d mlg-ulb/creditcardfraud -p .\data\raw
Expand-Archive -Path .\data\raw\creditcardfraud.zip -DestinationPath .\data\raw -Force
```

## Espelhamento Opcional no Google Drive (Backup / Colab)

- Caminho sugerido no Drive: `MyDrive/ml-portfolio/02-credit-card-fraud/data/`
- Variável de ambiente para override em `src/config.py`: `ML_DATA_DIR`
