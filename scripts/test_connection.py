import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

# carregar variáveis do .env
load_dotenv()

# montar string de conexão
engine = create_engine(
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

# testar conexão
try:
    with engine.connect() as conn:
        print("✅ Conexão com PostgreSQL funcionando!")
except Exception as e:
    print("❌ Erro na conexão:")
    print(e)