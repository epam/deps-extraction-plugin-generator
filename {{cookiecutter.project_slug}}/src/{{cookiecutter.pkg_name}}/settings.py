from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    instrumentation_enabled: bool = False
