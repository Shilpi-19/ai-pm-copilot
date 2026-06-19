# """Centralized settings, loaded from environment / .env."""
# from functools import lru_cache
# from pydantic_settings import BaseSettings, SettingsConfigDict


# class Settings(BaseSettings):
#     model_config = SettingsConfigDict(env_file=".env", extra="ignore")

#     anthropic_api_key: str = ""
#     anthropic_model: str = "claude-sonnet-4-6"  # verify current string in docs
#     tavily_api_key: str = ""
#     database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/aipm"
#     langsmith_api_key: str = ""
#     langsmith_tracing: bool = False
#     langsmith_project: str = "ai-pm-copilot"
#     app_env: str = "development"
#     cors_origins: str = "http://localhost:3000"

#     @property
#     def cors_origin_list(self) -> list[str]:
#         return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


# @lru_cache
# def get_settings() -> Settings:
#     return Settings()



"""Centralized settings, loaded from environment / .env."""
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    anthropic_api_key: str = ""
    anthropic_model: str = "claude-sonnet-4-6"  # verify current string in docs

    # Generic, provider-agnostic LLM settings (OpenAI-compatible). Defaults point
    # at Google Gemini's free OpenAI-compatible endpoint. To switch providers,
    # change only these three in .env (no code change):
    #   Groq:       LLM_BASE_URL=https://api.groq.com/openai/v1
    #   OpenRouter: LLM_BASE_URL=https://openrouter.ai/api/v1
    llm_api_key: str = ""
    llm_base_url: str = "https://generativelanguage.googleapis.com/v1beta/openai/"
    llm_model: str = "gemini-2.5-flash"  # verify current name in Google AI Studio

    tavily_api_key: str = ""
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/aipm"
    langsmith_api_key: str = ""
    langsmith_tracing: bool = False
    langsmith_project: str = "ai-pm-copilot"
    app_env: str = "development"
    cors_origins: str = "http://localhost:3000"

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()