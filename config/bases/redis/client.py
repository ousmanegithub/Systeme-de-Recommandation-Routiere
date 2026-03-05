import os
import logging

logger = logging.getLogger(__name__)

REDIS_HOST = os.getenv('REDIS_HOST', 'redis')
REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))


def get_redis():
    """Retourne une connexion Redis."""
    try:
        import redis
    except ImportError:
        logger.warning("redis-py non installé — Redis indisponible.")
        raise RuntimeError(
            "Le driver Redis n'est pas installé. "
            "Installez redis ou lancez via Docker."
        )
    return redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)