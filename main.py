import os
import shutil
import logging
import pandas as pd
from datetime import datetime

# =========================
# Configuração de LOG
# =========================
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Início do pipeline")

try:
    # Data atual
    hoje = datetime.now()
    year = hoje.year
    month = f"{hoje.month:02d}"
    day = f"{hoje.day:02d}"

    # Caminhos locais
    raw_path = f"data/raw/year={year}/month={month}/day={day}"
    processed_path = f"data/processed/year={year}/month={month}/day={day}"

    # Criar pastas
    os.makedirs(raw_path, exist_ok=True)
    os.makedirs(processed_path, exist_ok=True)

    logging.info("Pastas criadas com sucesso")

    # Extract
    df = pd.read_csv("dados.csv")
    logging.info("Arquivo CSV lido com sucesso")

    # Transform
    df_filtrado = df[df["idade"] >= 30]
    logging.info("Transformação aplicada (idade >= 30)")

    # Load Parquet
    df.to_parquet(f"{raw_path}/dados.parquet", index=False)
    df_filtrado.to_parquet(
        f"{processed_path}/dados_filtrados.parquet", index=False
    )
    logging.info("Arquivos Parquet salvos localmente")

    logging.info("Pipeline finalizado com sucesso")

except Exception as e:
    logging.error(f"Erro no pipeline: {e}")