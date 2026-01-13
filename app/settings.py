from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
	openai_api_key: str = Field(...)
	llm_model: str = Field(default="gpt-4o-mini")
	llm_timeout_seconds: int = Field(default=15)

	log_level: str = Field(default="INFO")

	model_config = SettingsConfigDict(
		env_file=".env",
		env_file_encoding="utf-8",
		extra="ignore",
	)


settings = Settings()

