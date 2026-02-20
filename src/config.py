"""
Configuration settings for AI4U Backend.
"""

from pathlib import Path

from loguru import logger
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


# Load the local environment variables
from dotenv import load_dotenv
ENV_LOCAL_FILE = Path(__file__).resolve().parent.parent / ".env.local"
load_dotenv(dotenv_path=ENV_LOCAL_FILE)



class Settings(BaseSettings):    
    """
    Application settings with AWS Secrets Manager integration.

    Uses model_validator to load secrets AFTER initial Pydantic loading,
    giving AWS Secrets Manager the highest priority.
    """

    model_config = SettingsConfigDict(
        env_file=(str(ENV_LOCAL_FILE), ".env"), # default env file
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Environment Configuration
    ENVIRONMENT: str = "development"

    CELERY_BROKER_URL: str = ""
    CELERY_RESULT_BACKEND: str = ""


    @model_validator(mode="after")
    def load_secrets_from_aws(self) -> "Settings":
 
        is_local = self.ENVIRONMENT.lower() in ("local", "test", "testing")

        if is_local:
            # In local environment, use container env vars with .env.local as fallback.
            logger.info("[INFO] : Loading settings from environment/.env.local")
            return self

        else:
            logger.info("[INFO] : Loading secrets from AWS Secrets Manager")

            # Load the env from AWS Secrets Manager
            # Call the secret manager to get the env
            # secret_manager = boto3.client("secretsmanager")
            # response = secret_manager.get_secret(SecretId=self.SECRET_NAME)
            # secret = response["SecretString"]
            # env = json.loads(secret)
            # for key, value in env.items():
            #     setattr(self, key, value)

            return self


# Create settings instance
settings = Settings()