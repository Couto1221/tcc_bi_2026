import os
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine

# carregar .env
load_dotenv()

# conexão postgres
engine = create_engine(
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

# caminho do arquivo
file_path = "data/raw/Empresas0.csv"

print("📂 Lendo CSV...")

df = pd.read_csv(
    file_path,
    sep=';',
    encoding='latin1',
    header=None
)

# nomes das colunas (oficial Receita)
df.columns = [
    "cnpj_basico",
    "razao_social",
    "natureza_juridica",
    "qualificacao_responsavel",
    "capital_social",
    "porte_empresa",
    "ente_federativo_responsavel"
]

print("💾 Subindo para o banco...")

df.to_sql(
    "empresas",
    engine,
    schema="raw",
    if_exists="replace",
    index=False,
    chunksize=10000
)

print("✅ Carga finalizada!")