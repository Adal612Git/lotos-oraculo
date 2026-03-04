"""
Configuration settings for El Oráculo Determinista
"""
import os
from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Project paths
    PROJECT_ROOT: Path = Path(__file__).parent.parent
    DATA_DIR: Path = PROJECT_ROOT / "data"
    
    # Database
    DATABASE_URL: str = f"sqlite:///{DATA_DIR / 'oraculo.db'}"
    
    # API
    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8000
    API_RELOAD: bool = True
    
    # ML Models
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    EMBEDDING_DIM: int = 384
    
    # Monte Carlo
    MC_ITERATIONS: int = 10000
    MC_WORKERS: int = 4
    
    # Bayesian Inference
    BAYESIAN_CHAINS: int = 4
    BAYESIAN_SAMPLES: int = 2000
    
    # Scoring Weights (will be learned via gradient descent)
    # Market weights
    W_OPPORTUNITY: float = 0.4
    W_SENTIMENT: float = 0.3
    W_TREND: float = 0.3
    
    # Financial weights
    W_LTV: float = 0.4
    W_CHURN: float = 0.3
    W_WTP: float = 0.3
    
    # Execution weights
    W_COMPLEXITY: float = 0.4
    W_TEAM_FIT: float = 0.3
    W_TIME: float = 0.3
    
    # Risk tolerance (0.0 = risk-averse, 1.0 = risk-seeking)
    RISK_TOLERANCE: float = 0.5
    
    # Data Collection
    SCRAPING_ENABLED: bool = False  # Disabled for MVP
    CACHE_TTL: int = 86400  # 24 hours
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Global settings instance
settings = Settings()

# Ensure data directory exists
settings.DATA_DIR.mkdir(parents=True, exist_ok=True)
