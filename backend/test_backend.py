"""
Test script to verify backend functionality
Creates sample ideas and runs analysis
"""
import sys
sys.path.append('c:\\Users\\Rick\\Documents\\LotosTechnologies\\Lotos Quant\\lotos-oraculo\\backend')

from models.database import init_db, SessionLocal, Idea, MarketData, FinancialMetrics, TechnicalMetrics
from scoring.matrix_evaluator import MatrixEvaluator

def create_sample_ideas():
    """Create sample ideas for testing"""
    db = SessionLocal()
    scorer = MatrixEvaluator()
    
    print("[*] Initializing database...")
    init_db()
    
    # Sample Idea 1: WhatsApp Catalog SaaS (HIGH POTENTIAL)
    print("\n[*] Creating Sample Idea 1: WhatsApp Catalog SaaS")
    idea1 = Idea(
        name="WhatsApp Catalog + Checkout",
        description="Sistema simple de pedidos, catalogo y carrito integrado al WhatsApp de restaurantes o tiendas pequenas",
        category="saas",
        target_market="Restaurantes y tiendas en LATAM",
        niches=["whatsapp-commerce", "micro-negocio", "latam"]
    )
    db.add(idea1)
    db.flush()
    
    market1 = MarketData(
        idea_id=idea1.id,
        search_volume=8000,
        trend_direction="up",
        trend_growth_pct=20.0,
        competitor_count=8,
        avg_competitor_rating=3.9,
        review_count=450,
        positive_reviews_pct=70.0,
        negative_reviews_pct=25.0
    )
    db.add(market1)
    
    financial1 = FinancialMetrics(
        idea_id=idea1.id,
        estimated_price=49.0,
        pricing_model="subscription",
        estimated_wtp=75.0,
        estimated_cac=80.0,
        estimated_ltv=600.0,
        ltv_cac_ratio=7.5,
        estimated_churn_pct=3.5,
        estimated_arpu=49.0,
        estimated_first_year_revenue=150000,
        estimated_customers_year1=250
    )
    db.add(financial1)
    
    technical1 = TechnicalMetrics(
        idea_id=idea1.id,
        functional_scope=3,
        integrations_complexity=4,
        persistence_complexity=2,
        ui_complexity=2,
        infrastructure_complexity=2,
        complexity_index=13,
        team_size_required=1,
        estimated_weeks=14.0,
        has_required_skills=True,
        requires_paid_services=False,
        requires_hardware=False
    )
    db.add(technical1)
    
    # Sample Idea 2: Indie Game (HIGH RISK)
    print("[*] Creating Sample Idea 2: Indie RPG Game")
    idea2 = Idea(
        name="NEON Indie RPG",
        description="Videojuego indie narrativo basado en el universo Ex Nihilo con mecanicas de exploracion y combate",
        category="game",
        target_market="Gamers indie, fans de RPG narrativos",
        niches=["indie-rpg", "narrative-game", "steam"]
    )
    db.add(idea2)
    db.flush()
    
    market2 = MarketData(
        idea_id=idea2.id,
        search_volume=25000,
        trend_direction="up",
        trend_growth_pct=10.0,
        competitor_count=5000,
        avg_competitor_rating=4.3,
        review_count=12000,
        positive_reviews_pct=85.0,
        negative_reviews_pct=10.0
    )
    db.add(market2)
    
    financial2 = FinancialMetrics(
        idea_id=idea2.id,
        estimated_price=19.99,
        pricing_model="one-time",
        estimated_wtp=25.0,
        estimated_cac=5.0,
        estimated_ltv=19.99,
        ltv_cac_ratio=4.0,
        estimated_churn_pct=0.0,
        estimated_arpu=19.99,
        estimated_first_year_revenue=120000,
        estimated_customers_year1=6000
    )
    db.add(financial2)
    
    technical2 = TechnicalMetrics(
        idea_id=idea2.id,
        functional_scope=5,
        integrations_complexity=3,
        persistence_complexity=4,
        ui_complexity=5,
        infrastructure_complexity=3,
        complexity_index=20,
        team_size_required=3,
        estimated_weeks=52.0,
        has_required_skills=False,
        requires_paid_services=True,
        requires_hardware=False
    )
    db.add(technical2)
    
    # Sample Idea 3: Developer Tool (MEDIUM)
    print("[*] Creating Sample Idea 3: React Component Library")
    idea3 = Idea(
        name="Premium React UI Library",
        description="Libreria de componentes UI/UX premium para SaaS con animaciones y accesibilidad integrada",
        category="tool",
        target_market="Desarrolladores React, startups B2B",
        niches=["react", "ui-components", "b2d"]
    )
    db.add(idea3)
    db.flush()
    
    market3 = MarketData(
        idea_id=idea3.id,
        search_volume=15000,
        trend_direction="up",
        trend_growth_pct=12.0,
        competitor_count=25,
        avg_competitor_rating=4.4,
        review_count=800,
        positive_reviews_pct=88.0,
        negative_reviews_pct=8.0
    )
    db.add(market3)
    
    financial3 = FinancialMetrics(
        idea_id=idea3.id,
        estimated_price=149.0,
        pricing_model="one-time",
        estimated_wtp=200.0,
        estimated_cac=50.0,
        estimated_ltv=149.0,
        ltv_cac_ratio=3.0,
        estimated_churn_pct=0.0,
        estimated_arpu=149.0,
        estimated_first_year_revenue=89400,
        estimated_customers_year1=600
    )
    db.add(financial3)
    
    technical3 = TechnicalMetrics(
        idea_id=idea3.id,
        functional_scope=4,
        integrations_complexity=2,
        persistence_complexity=1,
        ui_complexity=4,
        infrastructure_complexity=2,
        complexity_index=13,
        team_size_required=1,
        estimated_weeks=20.0,
        has_required_skills=True,
        requires_paid_services=False,
        requires_hardware=False
    )
    db.add(technical3)
    
    db.commit()
    
    # Analyze all ideas
    print("\n[*] Analyzing ideas...")
    for idea in [idea1, idea2, idea3]:
        print(f"\n{'='*60}")
        print(f"Analyzing: {idea.name}")
        print(f"{'='*60}")
        
        market = db.query(MarketData).filter(MarketData.idea_id == idea.id).first()
        financial = db.query(FinancialMetrics).filter(FinancialMetrics.idea_id == idea.id).first()
        technical = db.query(TechnicalMetrics).filter(TechnicalMetrics.idea_id == idea.id).first()
        
        scores = scorer.evaluate_idea(idea, market, financial, technical)
        
        print(f"[SCORES]")
        print(f"  Market Score:      {scores['market_score']:.1f}/100")
        print(f"  Financial Score:   {scores['financial_score']:.1f}/100")
        print(f"  Execution Score:   {scores['execution_score']:.1f}/100")
        print(f"  {'-'*29}")
        print(f"  OVERALL:           {scores['overall_score']:.1f}/100")
        print(f"\n[FINANCIALS]")
        print(f"  Expected Value:    ${scores['expected_value']:,.0f}")
        print(f"  Risk Factor:       {scores['risk_factor']:.2f}")
        print(f"  Risk-Adj EV:       ${scores['risk_adjusted_ev']:,.0f}")
        print(f"\n[EFFORT]")
        print(f"  Estimated Time:    {technical.estimated_weeks} weeks")
        print(f"  Complexity:        {technical.complexity_index}/25")
        print(f"  Team Size:         {technical.team_size_required}")
    
    print(f"\n{'='*60}")
    print("[SUCCESS] Sample data created successfully!")
    print("[INFO] Start the API with: cd backend && python -m api.main")
    print("[INFO] API docs will be at: http://localhost:8000/docs")
    print(f"{'='*60}\n")
    
    db.close()

if __name__ == "__main__":
    create_sample_ideas()
