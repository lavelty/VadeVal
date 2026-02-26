from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    public_base_url: str
    riot_client_id: str
    riot_client_secret: str
    riot_redirect_uri: str
    app_deeplink_scheme: str = "valpawlike"
    jwt_secret: str

    class Config:
        env_file = ".env"

settings = Settings()