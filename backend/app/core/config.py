from pydantic_settings import BaseSettings
from typing import Optional, List


class Settings(BaseSettings):
    """Application settings"""

    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "ChemicalGuard AI - 식품모양 생활화학제품 AI 판독 서비스"
    VERSION: str = "1.0.0"

    # CORS Settings
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    # AI Model Settings
    ANTHROPIC_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    USE_ANTHROPIC: bool = True  # True for Claude, False for OpenAI

    # Model Configuration
    VLM_MODEL: str = "claude-3-5-sonnet-20241022"  # or "gpt-4-vision-preview"
    VLM_WEIGHT: float = 0.7
    RECOGNITION_WEIGHT: float = 0.3

    # Image Processing
    MAX_IMAGE_SIZE: int = 5 * 1024 * 1024  # 5MB
    TARGET_IMAGE_SIZE: tuple[int, int] = (512, 512)
    ALLOWED_EXTENSIONS: set[str] = {"jpg", "jpeg", "png"}

    # Thresholds
    HIGH_RISK_THRESHOLD: float = 70.0
    MEDIUM_RISK_THRESHOLD: float = 40.0

    # Database (Optional)
    DATABASE_URL: Optional[str] = None

    # Redis (Optional)
    REDIS_URL: Optional[str] = "redis://localhost:6379"
    CACHE_ENABLED: bool = False
    CACHE_TTL: int = 86400  # 24 hours

    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Logging
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
