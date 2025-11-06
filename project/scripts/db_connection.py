import yaml
import sqlalchemy
import os
from dotenv import load_dotenv

load_dotenv()

def load_db_config(config_path="../config/db_config.yaml"):
    """
    Carrega as credenciais do banco a partir do YAML, 
    substituindo as variáveis de ambiente.
    """
    with open(config_path, "r", encoding="utf-8") as f:
        config_str = f.read()
        expanded_config = os.path.expandvars(config_str)
        return yaml.safe_load(expanded_config)

def get_engine(config_path="../config/db_config.yaml"):
    """Cria e retorna um SQLAlchemy engine para o MySQL."""
    cfg = load_db_config(config_path)
    
    user = cfg["mysql"]["user"]
    password = cfg["mysql"]["password"]
    host = cfg["mysql"]["host"]
    port = cfg["mysql"]["port"]
    database = cfg["mysql"]["database"]
    
    connection_str = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
    engine = sqlalchemy.create_engine(connection_str)
    return engine

def test_connection():
    """Testa a conexão com o banco de dados."""
    try:
        engine = get_engine()
        with engine.connect() as conn:
            result = conn.execute(sqlalchemy.text("SELECT 1"))
            print("✅ Conexão bem-sucedida:", result.scalar())
    except Exception as e:
        print("❌ Erro na conexão:", e)

# Execução direta (para testes)
if __name__ == "__main__":
    test_connection()
    