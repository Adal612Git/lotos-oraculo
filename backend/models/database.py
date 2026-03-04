"""
Database models for El Oráculo Determinista
"""
from datetime import datetime
from typing import List, Optional
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, JSON, ForeignKey, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from config import settings

Base = declarative_base()

class Idea(Base):
    """Main idea entity"""
    __tablename__ = "ideas"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, unique=True)
    description = Column(Text, nullable=False)
    category = Column(String(100), nullable=False)  # SaaS, Game, Comic, etc.
    target_market = Column(String(200))
    niches = Column(JSON)  # List of niche keywords
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    market_data = relationship("MarketData", back_populates="idea", cascade="all, delete-orphan")
    financial_metrics = relationship("FinancialMetrics", back_populates="idea", cascade="all, delete-orphan")
    technical_metrics = relationship("TechnicalMetrics", back_populates="idea", cascade="all, delete-orphan")
    scores = relationship("Score", back_populates="idea", cascade="all, delete-orphan")
    embeddings = relationship("IdeaEmbedding", back_populates="idea", cascade="all, delete-orphan", uselist=False)
    
    def __repr__(self):
        return f"<Idea(id={self.id}, name='{self.name}', category='{self.category}')>"


class MarketData(Base):
    """Market research data for an idea"""
    __tablename__ = "market_data"
    
    id = Column(Integer, primary_key=True, index=True)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    
    # Demand metrics
    search_volume = Column(Integer, default=0)
    trend_direction = Column(String(20))  # "up", "down", "flat"
    trend_growth_pct = Column(Float, default=0.0)
    
    # Competition
    competitor_count = Column(Integer, default=0)
    avg_competitor_rating = Column(Float)
    review_count = Column(Integer, default=0)
    
    # Sentiment
    positive_reviews_pct = Column(Float)
    negative_reviews_pct = Column(Float)
    
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    idea = relationship("Idea", back_populates="market_data")
    
    def __repr__(self):
        return f"<MarketData(idea_id={self.idea_id}, search_volume={self.search_volume})>"


class FinancialMetrics(Base):
    """Financial projections and unit economics"""
    __tablename__ = "financial_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    
    # Pricing
    estimated_price = Column(Float)
    pricing_model = Column(String(50))  # "one-time", "subscription", "freemium", "ads"
    
    # Unit economics
    estimated_wtp = Column(Float)  # Willingness to Pay
    estimated_cac = Column(Float)  # Customer Acquisition Cost
    estimated_ltv = Column(Float)  # Lifetime Value
    ltv_cac_ratio = Column(Float)
    
    # Retention
    estimated_churn_pct = Column(Float)  # Monthly churn %
    estimated_arpu = Column(Float)  # Average Revenue Per User
    
    # Projections
    estimated_first_year_revenue = Column(Float)
    estimated_customers_year1 = Column(Integer)
    
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    idea = relationship("Idea", back_populates="financial_metrics")
    
    def __repr__(self):
        return f"<FinancialMetrics(idea_id={self.idea_id}, ltv_cac_ratio={self.ltv_cac_ratio})>"


class TechnicalMetrics(Base):
    """Technical complexity and execution estimates"""
    __tablename__ = "technical_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    
    # Complexity factors (1-5 scale)
    functional_scope = Column(Integer, default=3)  # Number of core modules
    integrations_complexity = Column(Integer, default=3)
    persistence_complexity = Column(Integer, default=3)
    ui_complexity = Column(Integer, default=3)
    infrastructure_complexity = Column(Integer, default=3)
    
    # Derived complexity
    complexity_index = Column(Integer)  # Sum of above (5-25)
    
    # Team & time
    team_size_required = Column(Integer, default=1)
    estimated_weeks = Column(Float)
    has_required_skills = Column(Boolean, default=True)
    
    # Dependencies
    requires_paid_services = Column(Boolean, default=False)
    requires_hardware = Column(Boolean, default=False)
    
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    idea = relationship("Idea", back_populates="technical_metrics")
    
    def __repr__(self):
        return f"<TechnicalMetrics(idea_id={self.idea_id}, complexity_index={self.complexity_index})>"


class Score(Base):
    """Calculated scores for an idea"""
    __tablename__ = "scores"
    
    id = Column(Integer, primary_key=True, index=True)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    
    # Component scores (0-100)
    market_score = Column(Float)
    financial_score = Column(Float)
    execution_score = Column(Float)
    
    # Overall score (0-100)
    overall_score = Column(Float)
    
    # Risk-adjusted metrics
    risk_factor = Column(Float)  # 0.0-1.0
    expected_value = Column(Float)  # EV in USD
    risk_adjusted_ev = Column(Float)
    
    # Monte Carlo results
    mc_p10_weeks = Column(Float)  # 10th percentile (optimistic)
    mc_p50_weeks = Column(Float)  # Median
    mc_p90_weeks = Column(Float)  # 90th percentile (pessimistic)
    
    mc_p10_revenue = Column(Float)
    mc_p50_revenue = Column(Float)
    mc_p90_revenue = Column(Float)
    
    # Bayesian probability of success
    success_probability = Column(Float)  # 0.0-1.0
    
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    idea = relationship("Idea", back_populates="scores")
    
    def __repr__(self):
        return f"<Score(idea_id={self.idea_id}, overall={self.overall_score:.1f}, ev={self.risk_adjusted_ev})>"


class IdeaEmbedding(Base):
    """Vector embeddings for NLP analysis"""
    __tablename__ = "idea_embeddings"
    
    id = Column(Integer, primary_key=True, index=True)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False, unique=True)
    
    # Embeddings stored as JSON array
    embedding_vector = Column(JSON, nullable=False)  # 384-dim for all-MiniLM-L6-v2
    
    # Dimensionality reduction coordinates for visualization
    pca_2d = Column(JSON)  # [x, y]
    tsne_2d = Column(JSON)
    umap_2d = Column(JSON)
    umap_3d = Column(JSON)  # [x, y, z]
    
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    idea = relationship("Idea", back_populates="embeddings")
    
    def __repr__(self):
        return f"<IdeaEmbedding(idea_id={self.idea_id})>"


# Database engine and session
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """Dependency for FastAPI to get DB session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)
    print("[OK] Database initialized successfully")

if __name__ == "__main__":
    init_db()
