# El Oráculo Determinista

**Quantitative Venture Capital Engine** for evaluating business ideas using mathematical models and formal methods.

## 🎯 Purpose

Analyze 32 business ideas objectively using:
- **NLP & Algebra Lineal**: Text vectorization, PCA/t-SNE/UMAP for market clustering
- **Probability & Statistics**: Bayesian inference, Monte Carlo simulations
- **Optimization**: Gradient descent for weight learning
- **Graph Theory**: PageRank for market ecosystem analysis

## 🏗️ Architecture

```
Backend (Python):
├── FastAPI for REST API
├── SQLAlchemy + SQLite for data
├── Scikit-learn for ML
├── NetworkX for graphs
└── PyMC for Bayesian inference

Frontend (TypeScript):
├── Next.js 14 + React
├── Recharts + Three.js for viz
└── TailwindCSS for premium UI
```

## 🚀 Quick Start

### Backend

```bash
cd backend
pip install -r requirements.txt
python -m api.main
# Server runs at http://localhost:8000
# API docs at http://localhost:8000/docs
```

### Frontend

```bash
cd frontend
npm install
npm run dev
# Dashboard at http://localhost:3000
```

## 📊 Scoring Formula

Each idea gets three component scores (0-100):

**Market Score** = `w₁·opportunity_index + w₂·sentiment + w₃·trend`

**Financial Score** = `w₄·ltv_ratio + w₅·churn + w₆·wtp`

**Execution Score** = `w₇·complexity + w₈·team_fit + w₉·time`

**Overall** = `(market + financial + execution) / 3`

**Risk-Adjusted EV** = `expected_value × (1 - risk) × (overall / 100)`

## 🔬 Mathematical Foundations

### Dimensionality Reduction
- **PCA**: `O(min(n²p, p²n))` using SVD
- **t-SNE**: `O(n log n)` using Barnes-Hut
- **UMAP**: `O(n^1.14)` for neighbor search

### Monte Carlo
- Run N=10,000 simulations
- Sample from distributions (time, cost, revenue)
- Output percentiles (p10, p50, p90)

### Bayesian Inference
```
p(θ|X) = p(X|θ)·π(θ) / p(X)
```
Update success probability as data arrives.

## 📖 API Examples

### Create Idea
```bash
curl -X POST http://localhost:8000/api/ideas/full \
  -H "Content-Type: application/json" \
  -d '{
    "idea": {
      "name": "WhatsApp Catalog SaaS",
      "description": "Sistema de pedidos integrado a WhatsApp para restaurantes",
      "category": "saas",
      "target_market": "Restaurantes en LATAM"
    },
    "market_data": {
      "search_volume": 5000,
      "trend_direction": "up",
      "trend_growth_pct": 15.0,
      "competitor_count": 12,
      "avg_competitor_rating": 4.2
    },
    "financial": {
      "estimated_price": 49.0,
      "pricing_model": "subscription",
      "estimated_wtp": 75.0,
      "estimated_cac": 100.0,
      "estimated_ltv": 500.0,
      "estimated_churn_pct": 4.0,
      "estimated_first_year_revenue": 120000
    },
    "technical": {
      "functional_scope": 3,
      "integrations_complexity": 4,
      "persistence_complexity": 2,
      "ui_complexity": 3,
      "infrastructure_complexity": 2,
      "estimated_weeks": 16,
      "has_required_skills": true
    }
  }'
```

### Analyze Idea
```bash
curl -X POST http://localhost:8000/api/analyze/1
```

### List All Ideas
```bash
curl http://localhost:8000/api/ideas
```

## 🎨 Dashboard Features

- **Overview Table**: Sort by score, EV, time
- **Idea Detail**: Radar chart, Monte Carlo distributions, timeline
- **3D Market Map**: Interactive scatter plot (UMAP)
- **Comparison**: Side-by-side analysis
- **Settings**: Adjust weights and risk tolerance

## 🧪 Testing

```bash
cd backend
pytest tests/ -v --cov
```

## 📚 Documentation

See [`docs/mathematical_foundations.md`](docs/mathematical_foundations.md) for detailed formulas and complexity analysis.

## 🛣️ Roadmap

- [x] Phase 1: Foundation (database, API, scoring)
- [ ] Phase 2: NLP & vectorization
- [ ] Phase 3: Bayesian inference & Monte Carlo
- [ ] Phase 4: Graph analysis
- [ ] Phase 5: Premium dashboard
- [ ] Phase 6: Web scraping & automation

## 📄 License

Proprietary - Lotos Technologies © 2026
