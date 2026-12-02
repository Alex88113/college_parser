from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

import logging

class RedisConfig(BaseSettings):
    REDIS_PORT: int = 6379
    REDIS_HOST: str = 'localhost'
    REDIS_PASSWORD: str = 'redis'
    REDIS_USER: str = 'redis'
    REDIS_DB: int = 0

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

@lru_cache(maxsize=1)
def get_redis_config() -> RedisConfig:
    return RedisConfig()

logging.debug(f"Get redis config: {get_redis_config()}")
