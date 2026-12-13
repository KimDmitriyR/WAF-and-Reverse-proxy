from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Все настройки приложения в одном месте.

    Значения берутся из переменных окружения с префиксом WAF_
    (например, WAF_MODE=block) или из файла .env. Если ничего не задано,
    используются значения по умолчанию, указанные ниже.
    """

    model_config = SettingsConfigDict(env_prefix="WAF_", env_file=".env", extra="ignore")

    # Куда пересылаем чистые запросы
    upstream_url: str = "http://localhost:9000"

    # monitor: только фиксируем подозрительное, block: реально блокируем
    mode: str = "monitor"

    # Redis подключаем позже; None значит "хранить всё в памяти процесса"
    redis_url: str | None = None

    # Сколько байт тела проверяем. Остальное не читаем ради скорости
    max_body_inspect: int = 65536

    # Пороги Risk Score: с какого значения капча и с какого бан
    risk_captcha: int = 60
    risk_block: int = 100


settings = Settings()
