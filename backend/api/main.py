"""
FastAPI application for El Oráculo Determinista
"""
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

from models.database import (
    get_db, init_db, 
    Idea, MarketData, FinancialMetrics, TechnicalMetrics, Score
)
from scoring.matrix_evaluator import MatrixEvaluator

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler"""
    # Startup
    init_db()
    print("[OK] El Oraculo Determinista API started")
    yield
    # Shutdown (if needed)

# Initialize FastAPI app with lifespan
app = FastAPI(
    title="El Oráculo Determinista",
    description="Quantitative venture capital engine for evaluating business ideas",
    version="0.1.0",
    lifespan=lifespan
)

# CORS middleware (allow frontend to connect from anywhere in development)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for local development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize scorer
scorer = MatrixEvaluator()

# ============ Pydantic Schemas ============

class IdeaCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=200)
    description: str = Field(..., min_length=10)
    category: str = Field(..., description="Category: saas, api, tool, game, comic, manga, design_asset, course, other")
    target_market: Optional[str] = None
    niches: Optional[List[str]] = []

class IdeaResponse(BaseModel):
    id: int
    name: str
    description: str
    category: str
    target_market: Optional[str]
    niches: Optional[List[str]]
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

class MarketDataCreate(BaseModel):
    search_volume: int = Field(0, ge=0)
    trend_direction: str = Field("flat", pattern="^(up|down|flat)$")
    trend_growth_pct: float = 0.0
    competitor_count: int = Field(0, ge=0)
    avg_competitor_rating: Optional[float] = Field(None, ge=0, le=5)
    review_count: int = Field(0, ge=0)
    positive_reviews_pct: Optional[float] = Field(None, ge=0, le=100)
    negative_reviews_pct: Optional[float] = Field(None, ge=0, le=100)

class FinancialMetricsCreate(BaseModel):
    estimated_price: Optional[float] = Field(None, gt=0)
    pricing_model: str = Field("one-time", pattern="^(one-time|subscription|freemium|ads|hybrid)$")
    estimated_wtp: Optional[float] = Field(None, gt=0)
    estimated_cac: Optional[float] = Field(None, gt=0)
    estimated_ltv: Optional[float] = Field(None, gt=0)
    estimated_churn_pct: Optional[float] = Field(None, ge=0, le=100)
    estimated_arpu: Optional[float] = Field(None, gt=0)
    estimated_first_year_revenue: Optional[float] = Field(None, ge=0)
    estimated_customers_year1: Optional[int] = Field(None, ge=0)

class TechnicalMetricsCreate(BaseModel):
    functional_scope: int = Field(3, ge=1, le=5)
    integrations_complexity: int = Field(3, ge=1, le=5)
    persistence_complexity: int = Field(3, ge=1, le=5)
    ui_complexity: int = Field(3, ge=1, le=5)
    infrastructure_complexity: int = Field(3, ge=1, le=5)
    team_size_required: int = Field(1, ge=1, le=100)
    estimated_weeks: Optional[float] = Field(None, gt=0)
    has_required_skills: bool = True
    requires_paid_services: bool = False
    requires_hardware: bool = False

class IdeaFullCreate(BaseModel):
    """Create idea with all associated data"""
    idea: IdeaCreate
    market_data: Optional[MarketDataCreate] = None
    financial: Optional[FinancialMetricsCreate] = None
    technical: Optional[TechnicalMetricsCreate] = None

class ScoreResponse(BaseModel):
    id: int
    idea_id: int
    market_score: float
    financial_score: float
    execution_score: float
    overall_score: float
    risk_factor: float
    expected_value: float
    risk_adjusted_ev: float
    success_probability: Optional[float]
    timestamp: datetime
    
    model_config = ConfigDict(from_attributes=True)

class IdeaWithScore(IdeaResponse):
    """Idea with latest score"""
    latest_score: Optional[ScoreResponse] = None

# ============ API Endpoints ============

@app.get("/")
async def root():
    """Health check"""
    return {
        "status": "online",
        "service": "El Oráculo Determinista",
        "version": "0.1.0"
    }

@app.post("/api/ideas", response_model=IdeaResponse, status_code=status.HTTP_201_CREATED)
async def create_idea(idea_data: IdeaCreate, db: Session = Depends(get_db)):
    """Create a new idea"""
    # Check for duplicate name
    existing = db.query(Idea).filter(Idea.name == idea_data.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Idea with this name already exists")
    
    idea = Idea(**idea_data.model_dump())
    db.add(idea)
    db.commit()
    db.refresh(idea)
    return idea

@app.post("/api/ideas/full", response_model=IdeaResponse, status_code=status.HTTP_201_CREATED)
async def create_idea_full(data: IdeaFullCreate, db: Session = Depends(get_db)):
    """Create idea with all associated data at once"""
    # Create idea
    idea = Idea(**data.idea.model_dump())
    db.add(idea)
    db.flush()  # Get ID without committing
    
    # Add market data
    if data.market_data:
        market = MarketData(idea_id=idea.id, **data.market_data.model_dump())
        db.add(market)
    
    # Add financial metrics
    if data.financial:
        financial = FinancialMetrics(idea_id=idea.id, **data.financial.model_dump())
        # Calculate LTV/CAC ratio
        if financial.estimated_ltv and financial.estimated_cac:
            financial.ltv_cac_ratio = financial.estimated_ltv / financial.estimated_cac
        db.add(financial)
    
    # Add technical metrics
    if data.technical:
        technical = TechnicalMetrics(idea_id=idea.id, **data.technical.model_dump())
        # Calculate complexity index
        technical.complexity_index = (
            technical.functional_scope +
            technical.integrations_complexity +
            technical.persistence_complexity +
            technical.ui_complexity +
            technical.infrastructure_complexity
        )
        db.add(technical)
    
    db.commit()
    db.refresh(idea)
    return idea

@app.get("/api/ideas", response_model=List[IdeaWithScore])
async def list_ideas(
    category: Optional[str] = None,
    min_score: Optional[float] = None,
    db: Session = Depends(get_db)
):
    """List all ideas with optional filters"""
    query = db.query(Idea)
    
    if category:
        query = query.filter(Idea.category == category)
    
    ideas = query.all()
    
    # Attach latest scores
    result = []
    for idea in ideas:
        latest_score = db.query(Score).filter(
            Score.idea_id == idea.id
        ).order_by(Score.timestamp.desc()).first()
        
        if min_score and (not latest_score or latest_score.overall_score < min_score):
            continue
        
        idea_dict = IdeaResponse.model_validate(idea).model_dump()
        idea_dict['latest_score'] = ScoreResponse.model_validate(latest_score) if latest_score else None
        result.append(idea_dict)
    
    return result

@app.get("/api/ideas/{idea_id}", response_model=IdeaResponse)
async def get_idea(idea_id: int, db: Session = Depends(get_db)):
    """Get single idea by ID"""
    idea = db.query(Idea).filter(Idea.id == idea_id).first()
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    return idea

@app.post("/api/analyze/{idea_id}", response_model=ScoreResponse)
async def analyze_idea(idea_id: int, db: Session = Depends(get_db)):
    """Trigger full analysis and scoring of an idea"""
    idea = db.query(Idea).filter(Idea.id == idea_id).first()
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    # Get associated data
    market_data = db.query(MarketData).filter(MarketData.idea_id == idea_id).order_by(MarketData.timestamp.desc()).first()
    financial = db.query(FinancialMetrics).filter(FinancialMetrics.idea_id == idea_id).order_by(FinancialMetrics.timestamp.desc()).first()
    technical = db.query(TechnicalMetrics).filter(TechnicalMetrics.idea_id == idea_id).order_by(TechnicalMetrics.timestamp.desc()).first()
    
    # Calculate scores
    scores = scorer.evaluate_idea(idea, market_data, financial, technical)
    
    # Save to database
    score_obj = Score(
        idea_id=idea_id,
        market_score=scores['market_score'],
        financial_score=scores['financial_score'],
        execution_score=scores['execution_score'],
        overall_score=scores['overall_score'],
        risk_factor=scores['risk_factor'],
        expected_value=scores['expected_value'],
        risk_adjusted_ev=scores['risk_adjusted_ev'],
        success_probability=None  # Will be calculated by Bayesian engine later
    )
    db.add(score_obj)
    db.commit()
    db.refresh(score_obj)
    
    return score_obj

@app.get("/api/scores/{idea_id}", response_model=List[ScoreResponse])
async def get_scores(idea_id: int, db: Session = Depends(get_db)):
    """Get all scores for an idea (historical)"""
    scores = db.query(Score).filter(Score.idea_id == idea_id).order_by(Score.timestamp.desc()).all()
    return scores

@app.delete("/api/ideas/{idea_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_idea(idea_id: int, db: Session = Depends(get_db)):
    """Delete an idea and all associated data"""
    idea = db.query(Idea).filter(Idea.id == idea_id).first()
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    db.delete(idea)
    db.commit()
    return None

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api.main:app", host="127.0.0.1", port=8000, reload=True)

