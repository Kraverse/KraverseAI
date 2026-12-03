from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    ollama_url: str = "http://localhost:11434"
    chat_model: str = "llama3.2:3b"
    embedding_model: str = "nomic-embed-text"
    top_k: int = 5
    database_path: str = "data/knowledge.db"

    # Groq uses an OpenAI-compatible Chat Completions endpoint.
    llm_provider: str = "groq"
    llm_api_key: str = ""
    llm_model: str = "openai/gpt-oss-120b"
    llm_base_url: str = "https://api.groq.com/openai/v1"
    cors_origins: str = "*"
    rate_limit_per_minute: int = 20

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="KRAVERSE_",
        extra="ignore",
    )


settings = Settings()
