# redis_db.py
import redis
import json
from typing import Optional

# Configuração do Redis (em produção, use variáveis de ambiente)
REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0 

# Variável de estado para checar se o Redis está ativo
REDIS_ENABLED = False

try:
    # Tenta conectar ao Redis
    redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB, decode_responses=True)
    redis_client.ping()
    print(f"Conexão com Redis em {REDIS_HOST}:{REDIS_PORT} estabelecida com sucesso.")
    REDIS_ENABLED = True
except redis.exceptions.ConnectionError as e:
    # Se a conexão falhar, desabilita o cache, mas o app continua rodando
    print(f"ATENÇÃO: Não foi possível conectar ao Redis. O caching não será utilizado. Erro: {e}")

def get_cache(key: str) -> Optional[str]:
    """Busca um valor em cache (string JSON)."""
    if not REDIS_ENABLED: return None
    try:
        return redis_client.get(key)
    except Exception as e:
        print(f"Erro ao buscar cache para {key}: {e}")
        return None

def set_cache(key: str, data: str, expire_seconds: int = 300) -> None:
    """Salva um valor em cache (string JSON) com tempo de expiração (TTL)."""
    if not REDIS_ENABLED: return
    try:
        # ex=expire_seconds define o tempo de vida do cache (padrão 5 minutos)
        redis_client.set(key, data, ex=expire_seconds)
    except Exception as e:
        print(f"Erro ao salvar cache para {key}: {e}")

def delete_cache(key: str) -> None:
    """Remove um valor do cache (invalidação)."""
    if not REDIS_ENABLED: return
    try:
        redis_client.delete(key)
        print(f"Cache '{key}' invalidado.")
    except Exception as e:
        print(f"Erro ao deletar cache para {key}: {e}")

# Chave de cache para a lista completa de livros
CACHE_KEY_ALL_LIVROS = "all_livros"