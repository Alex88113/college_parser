import os

import pytest

from src.college_parser.configs.user_config import get_user_settings


class TestValidConfig:
    """
    Тестирование валидного пользовательского конфига
    """

    @pytest.fixture
    def get_env_data(self) -> dict[str, str]:
        """
        Подготавливаем данные из .env для тестов"""
        return {
            "username": os.getenv(secrets.JOURNAL_NAME), # noqa
            "password": os.getenv(secrets.JOURNAL_PASSWORD), # noqa
            "application_key": os.getenv(secrets.APP_KEY), # noqa
            "auth_url": os.getenv(secrets.AUTH_URL), # noqa
            "base_url": os.getenv(secrets.BASE_URL), # noqa
        }

    def test_username(self, get_env_data) -> None:
        assert get_env_data.get("username") == get_user_settings().JOURNAL_NAME
        assert get_user_settings().JOURNAL_NAME is not None
        assert get_user_settings().JOURNAL_NAME != ""
        assert len(get_user_settings().JOURNAL_NAME) == len(get_env_data.get("username"))

    def test_app_key(self, get_env_data) -> None:
        assert get_env_data.get("application_key") == get_user_settings().APP_KEY
        assert get_user_settings().APP_KEY is not None
        assert len(get_user_settings().APP_KEY) > 20
        assert len(get_user_settings().APP_KEY) == len(get_env_data.get("application_key"))

        assert get_env_data.get("username") == get_user_settings.JOURNAL_NAME
        assert get_user_settings.JOURNAL_NAME is not None
        assert get_user_settings.JOURNAL_NAME != ""
        assert len(get_user_settings.JOURNAL_NAME) == len(get_env_data.get("username"))

    def test_password(self, get_env_data) -> None:
        assert get_env_data.get("password") == get_user_settings.JOURNAL_PASSWORD
        assert get_user_settings.JOURNAL_PASSWORD is not None
        assert get_user_settings.JOURNAL_PASSWORD != ""
        assert len(get_user_settings.JOURNAL_PASSWORD) == len(get_env_data.get("password"))


    def test_valid_urls(self, get_env_data) -> None:
        """
        Тестирование эндпоинта для авторизации
        """
        assert str(get_user_settings().AUTH_URL) == get_env_data.get("auth_url")
        assert str(get_user_settings().AUTH_URL) is not None
        assert len(str(get_user_settings().AUTH_URL)) > 5
        assert str(get_user_settings().AUTH_URL).startswith("https://")

        """
        Тестирование эндпоинта для парсинга
        """
        assert str(get_user_settings().BASE_URL) == get_env_data.get("base_url")
        assert str(get_user_settings().BASE_URL) is not None
        assert len(str(get_user_settings().BASE_URL)) > 10
        assert str(get_user_settings().BASE_URL).startswith("https://")
        
        assert str(get_user_settings.AUTH_URL) == get_env_data.get("auth_url")
        assert str(get_user_settings.AUTH_URL) is not None
        assert len(str(get_user_settings.AUTH_URL)) > 5
        assert str(get_user_settings.AUTH_URL).startswith("https://")

        """
        Тестирование эндпоинта для парсинга
        """
        assert str(get_user_settings.BASE_URL) == get_env_data.get("base_url")
        assert str(get_user_settings.BASE_URL) is not None
        assert len(str(get_user_settings.BASE_URL)) > 10
        assert str(get_user_settings.BASE_URL).startswith("https://")
        
