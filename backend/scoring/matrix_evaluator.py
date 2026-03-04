"""
Scoring engine - calculates market, financial, and execution scores
"""
import math
from typing import Dict, Optional
from models.database import Idea, MarketData, FinancialMetrics, TechnicalMetrics, Score
from config import settings

class MatrixEvaluator:
    """Evaluates ideas using the condition matrix"""
    
    def __init__(self):
        # Load weights from config (these will be learned via gradient descent later)
        self.market_weights = {
            'opportunity': settings.W_OPPORTUNITY,
            'sentiment': settings.W_SENTIMENT,
            'trend': settings.W_TREND
        }
        self.financial_weights = {
            'ltv': settings.W_LTV,
            'churn': settings.W_CHURN,
            'wtp': settings.W_WTP
        }
        self.execution_weights = {
            'complexity': settings.W_COMPLEXITY,
            'team_fit': settings.W_TEAM_FIT,
            'time': settings.W_TIME
        }
    
    def calculate_market_score(self, market_data: MarketData) -> float:
        """
        Calculate market score (0-100)
        
        Formula:
        - Opportunity Index = search_volume / (1 + competitors)
        - Sentiment Score = clamp((avg_rating - 3.0) * 25, 0, 100)
        - Trend Score = based on growth direction
        """
        if not market_data:
            return 50.0  # Neutral score if no data
        
        # Opportunity Index (normalized to 0-100)
        # Assuming search volume in range [0, 100000]
        raw_opportunity = market_data.search_volume / (1 + market_data.competitor_count)
        opportunity_score = min(100, (raw_opportunity / 1000) * 100)
        
        # Sentiment Score
        # Sweet spot is 4.2-4.5 stars (research shows this maximizes trust)
        if market_data.avg_competitor_rating:
            rating = market_data.avg_competitor_rating
            if 4.2 <= rating <= 4.5:
                sentiment_score = 100
            elif rating < 4.0:
                sentiment_score = max(0, (rating - 3.0) * 25)
            else:
                sentiment_score = max(0, 100 - (rating - 4.5) * 30)
        else:
            sentiment_score = 50  # Neutral if no data
        
        # Trend Score
        if market_data.trend_direction == "up":
            trend_score = min(100, 50 + market_data.trend_growth_pct * 10)
        elif market_data.trend_direction == "down":
            trend_score = max(0, 50 + market_data.trend_growth_pct * 10)
        else:
            trend_score = 50
        
        # Weighted sum
        market_score = (
            self.market_weights['opportunity'] * opportunity_score +
            self.market_weights['sentiment'] * sentiment_score +
            self.market_weights['trend'] * trend_score
        )
        
        return min(100, max(0, market_score))
    
    def calculate_financial_score(self, financial: FinancialMetrics) -> float:
        """
        Calculate financial score (0-100)
        
        Formula:
        - LTV/CAC ratio: healthy is >= 3
        - Churn: < 5% monthly is good
        - WTP Index: >= 1.0 means price is justified
        """
        if not financial:
            return 50.0
        
        # LTV/CAC Score
        if financial.ltv_cac_ratio:
            ltv_cac = financial.ltv_cac_ratio
            if ltv_cac >= 3:
                ltv_score = 100
            elif ltv_cac >= 1:
                ltv_score = (ltv_cac - 1) / 2 * 100
            else:
                ltv_score = 0
        else:
            ltv_score = 50
        
        # Churn Score (lower is better)
        # Industry average for B2B SaaS: 3.5% annual, ~0.3% monthly
        if financial.estimated_churn_pct is not None:
            churn_pct = financial.estimated_churn_pct
            if churn_pct <= 0.3:
                churn_score = 100
            elif churn_pct <= 5:
                churn_score = 100 - ((churn_pct - 0.3) / 4.7) * 100
            else:
                churn_score = 0
        else:
            churn_score = 50
        
        # WTP Score
        # WTP Index = estimated_wtp / estimated_price
        if financial.estimated_wtp and financial.estimated_price:
            wtp_index = financial.estimated_wtp / financial.estimated_price
            if wtp_index >= 1.0:
                wtp_score = 75 + min(25, (wtp_index - 1.0) * 50)
            else:
                wtp_score = wtp_index * 75
        else:
            wtp_score = 50
        
        # Weighted sum
        financial_score = (
            self.financial_weights['ltv'] * ltv_score +
            self.financial_weights['churn'] * churn_score +
            self.financial_weights['wtp'] * wtp_score
        )
        
        return min(100, max(0, financial_score))
    
    def calculate_execution_score(self, technical: TechnicalMetrics) -> float:
        """
        Calculate execution score (0-100)
        
        Formula:
        - Complexity: lower is better (5-25 scale)
        - Team fit: binary (have skills or not)
        - Time: faster is better (weeks)
        """
        if not technical:
            return 50.0
        
        # Complexity Score (inverted - lower complexity = higher score)
        # complexity_index ranges from 5 (trivial) to 25 (extremely complex)
        complexity_index = technical.complexity_index or 15
        complexity_score = max(0, 100 - (complexity_index - 5) * 5)
        
        # Team Fit Score
        team_fit_score = 100 if technical.has_required_skills else 50
        
        # Time Score (faster is better)
        # Assuming 52 weeks = 1 year as baseline
        # Projects < 12 weeks are ideal
        weeks = technical.estimated_weeks or 20
        if weeks <= 12:
            time_score = 100
        elif weeks <= 26:
            time_score = 100 - ((weeks - 12) / 14) * 50
        elif weeks <= 52:
            time_score = 50 - ((weeks - 26) / 26) * 50
        else:
            time_score = 0
        
        # Weighted sum
        execution_score = (
            self.execution_weights['complexity'] * complexity_score +
            self.execution_weights['team_fit'] * team_fit_score +
            self.execution_weights['time'] * time_score
        )
        
        return min(100, max(0, execution_score))
    
    def calculate_overall_score(
        self,
        market_score: float,
        financial_score: float,
        execution_score: float
    ) -> float:
        """
        Calculate overall score as weighted average
        For MVP, we use equal weights (can be learned later)
        """
        return (market_score + financial_score + execution_score) / 3
    
    def calculate_risk_factor(
        self,
        idea: Idea,
        technical: TechnicalMetrics,
        financial: FinancialMetrics
    ) -> float:
        """
        Calculate risk factor (0.0 = no risk, 1.0 = maximum risk)
        
        Factors:
        - Category risk (games are riskier than SaaS)
        - Complexity risk
        - Financial uncertainty
        """
        risk = 0.0
        
        # Category risk
        category_risks = {
            'saas': 0.3,
            'api': 0.25,
            'tool': 0.2,
            'game': 0.7,  # High risk per Steam data
            'comic': 0.6,
            'manga': 0.6,
            'design_asset': 0.4,
            'course': 0.35,
            'other': 0.5
        }
        risk += category_risks.get(idea.category.lower(), 0.5)
        
        # Complexity risk (high complexity = more risk)
        if technical and technical.complexity_index:
            complexity_risk = min(0.5, (technical.complexity_index - 5) / 40)
            risk += complexity_risk
        
        # Financial uncertainty
        if financial:
            if not financial.ltv_cac_ratio or financial.ltv_cac_ratio < 1:
                risk += 0.2
        
        return min(1.0, risk / 2)  # Normalize
    
    def calculate_expected_value(
        self,
        financial: FinancialMetrics,
        technical: TechnicalMetrics
    ) -> float:
        """
        Calculate Expected Value in USD
        
        EV = (Revenue - Costs) * success_probability
        
        For MVP, we use simplified formula:
        EV ≈ first_year_revenue - (weeks * weekly_cost)
        """
        if not financial or not technical:
            return 0.0
        
        revenue = financial.estimated_first_year_revenue or 0
        
        # Estimate cost (assume $2000/week for solo dev)
        weekly_cost = 2000
        weeks = technical.estimated_weeks or 20
        cost = weeks * weekly_cost
        
        ev = revenue - cost
        return ev
    
    def evaluate_idea(
        self,
        idea: Idea,
        market_data: Optional[MarketData],
        financial: Optional[FinancialMetrics],
        technical: Optional[TechnicalMetrics]
    ) -> Dict[str, float]:
        """
        Full evaluation of an idea
        Returns dict with all scores
        """
        market_score = self.calculate_market_score(market_data)
        financial_score = self.calculate_financial_score(financial)
        execution_score = self.calculate_execution_score(technical)
        overall_score = self.calculate_overall_score(market_score, financial_score, execution_score)
        
        risk_factor = self.calculate_risk_factor(idea, technical, financial)
        expected_value = self.calculate_expected_value(financial, technical)
        
        # Risk-adjusted EV
        risk_adjusted_ev = expected_value * (1 - risk_factor) * (overall_score / 100)
        
        return {
            'market_score': market_score,
            'financial_score': financial_score,
            'execution_score': execution_score,
            'overall_score': overall_score,
            'risk_factor': risk_factor,
            'expected_value': expected_value,
            'risk_adjusted_ev': risk_adjusted_ev
        }
