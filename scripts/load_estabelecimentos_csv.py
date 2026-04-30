import os
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine

load_dotenv()

engine = create_engine(
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

file_path = "data/raw/Estabelecimentos0.csv"

print("🚀 Iniciando carga em chunks...")

chunksize = 50000  # ajuste fino depois

columns = [
    "cnpj_basico",
    "cnpj_ordem",
    "cnpj_dv",
    "identificador_matriz_filial",
    "nome_fantasia",
    "situacao_cadastral",
    "data_situacao_cadastral",
    "motivo_situacao_cadastral",
    "nome_cidade_exterior",
    "pais",
    "data_inicio_atividade",
    "cnae_principal",
    "cnae_secundario",
    "tipo_logradouro",
    "logradouro",
    "numero",
    "complemento",
    "bairro",
    "cep",
    "uf",
    "municipio",
    "ddd_1",
    "telefone_1",
    "ddd_2",
    "telefone_2",
    "ddd_fax",
    "fax",
    "email",
    "situacao_especial",
    "data_situacao_especial"
]

chunk_iter = pd.read_csv(
    file_path,
    sep=';',
    encoding='latin1',
    header=None,
    names=columns,
    chunksize=chunksize,
    dtype=str  # evita erro de tipo
)

for i, chunk in enumerate(chunk_iter):
    print(f"📦 Processando chunk {i}...")

    chunk.to_sql(
        "estabelecimentos",
        engine,
        schema="raw",
        if_exists="append",
        index=False
    )

print("✅ Carga finalizada!")