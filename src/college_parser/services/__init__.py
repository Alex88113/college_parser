import asyncio

import redis.asyncio as redis

from src.college_parser.services.auth_services import get_post_response
from src.college_parser.services.redis_service import RedisService
from src.college_parser.utils.logger import logger
from src.college_parser.utils.validation_post_response import get_valid_post_response
from src.college_parser.configs.user_config import get_user_config
from src.college_parser.headers.post_headers import get_post_headers

async def main() -> None:
    redis_client = RedisService()
    print(await get_post_response(redis_client))

if __name__ == "__main__":
    asyncio.run(main())
