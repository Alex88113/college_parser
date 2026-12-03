from pydantic_settings import BaseSettings, SettingsConfigDict



class DBSettings(BaseSettings):
    PSQL_NAME: str = 'postgres'
    PSQL_PASSWORD: str = 'postgres'
    PSQL_HOST: str = 'localhost'
    PSQL_PORT: int = 5432
    DATABASE: str = 'college_db'

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        case_sensitive=True,  # ники переменных чувствительных к регистру
    )


config_db = DBSettings()
