from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    env: str = "development"
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "cluegrid_password"
    qdrant_url: str = "http://localhost:6333"
    gemini_api_key: str = ""
    ollama_host: str = "http://localhost:11434"
    llm_provider: str = "gemini"


settings = Settings()
