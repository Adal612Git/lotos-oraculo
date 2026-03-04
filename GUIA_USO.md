# Guía Práctica: Cómo Usar El Oráculo

## ✅ Tu API Está Funcionando

Tienes acceso a la interfaz Swagger en http://localhost:8000/docs - esto es una forma interactiva de probar el API.

---

## 📊 Opción 1: Ver las Ideas Actuales (Más Fácil)

Ya tienes 3 ideas de ejemplo en la base de datos. Para verlas:

1. En Swagger UI, busca **GET /api/ideas**
2. Click en la barra para expandirla
3. Click en **"Try it out"** (botón azul arriba a la derecha)
4. Click en **"Execute"** (botón azul grande)
5. Scroll abajo para ver la **Response body**

Verás algo como:
```json
[
  {
    "id": 1,
    "name": "WhatsApp Catalog + Checkout",
    "category": "saas",
    "latest_score": {
      "overall_score": 77.9,
      "risk_adjusted_ev": 71290
    }
  },
  ...
]
```

---

## 🔬 Opción 2: Analizar una Idea Existente

Para ver el análisis completo de una idea:

1. Busca **POST /api/analyze/{idea_id}**
2. Click → "Try it out"
3. En el campo `idea_id`, escribe: `1` (para la primera idea)
4. Click "Execute"
5. Verás el **desglose completo** de scores

Response:
```json
{
  "market_score": 72.3,
  "financial_score": 79.6,
  "execution_score": 81.9,
  "overall_score": 77.9,
  "risk_factor": 0.25,
  "expected_value": 122000,
  "risk_adjusted_ev": 71290
}
```

---

## ➕ Opción 3: Crear una Idea Nueva

Para añadir una de tus 32 ideas:

1. Busca **POST /api/ideas/full**
2. Click → "Try it out"
3. En "Request body", REEMPLAZA el JSON de ejemplo con tus datos:

```json
{
  "idea": {
    "name": "Tu Idea Aquí",
    "description": "Descripción detallada de la idea",
    "category": "saas",
    "target_market": "Tu mercado objetivo",
    "niches": ["niche1", "niche2"]
  },
  "market_data": {
    "search_volume": 5000,
    "trend_direction": "up",
    "trend_growth_pct": 15.0,
    "competitor_count": 10,
    "avg_competitor_rating": 4.0
  },
  "financial": {
    "estimated_price": 99.0,
    "pricing_model": "subscription",
    "estimated_wtp": 150.0,
    "estimated_cac": 100.0,
    "estimated_ltv": 800.0,
    "estimated_churn_pct": 3.0,
    "estimated_first_year_revenue": 200000,
    "estimated_customers_year1": 2000
  },
  "technical": {
    "functional_scope": 3,
    "integrations_complexity": 3,
    "persistence_complexity": 2,
    "ui_complexity": 3,
    "infrastructure_complexity": 2,
    "estimated_weeks": 16.0,
    "has_required_skills": true
  }
}
```

4. Click "Execute"
5. La idea se crea y recibes un ID
6. Luego usa **POST /api/analyze/{idea_id}** con ese ID para obtener los scores

---

## 🚀 Opción 4: Script Python (Más Rápido para 32 Ideas)

Si quieres añadir muchas ideas rápidamente, crea un archivo `add_my_ideas.py`:

```python
import requests

API_URL = "http://localhost:8000"

# Define tus 32 ideas aquí
ideas = [
    {
        "idea": {
            "name": "WhatsApp Catalog + Checkout",
            "description": "Sistema de pedidos para restaurantes",
            "category": "saas",
            "target_market": "Restaurantes LATAM"
        },
        "market_data": {
            "search_volume": 8000,
            "trend_direction": "up",
            "trend_growth_pct": 20.0,
            "competitor_count": 8,
            "avg_competitor_rating": 3.9
        },
        "financial": {
            "estimated_price": 49.0,
            "pricing_model": "subscription",
            "estimated_wtp": 75.0,
            "estimated_cac": 80.0,
            "estimated_ltv": 600.0,
            "estimated_churn_pct": 3.5,
            "estimated_first_year_revenue": 150000
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 4,
            "persistence_complexity": 2,
            "ui_complexity": 2,
            "infrastructure_complexity": 2,
            "estimated_weeks": 14.0,
            "has_required_skills": True
        }
    },
    # ... añade las otras 31 ideas aquí
]

# Crear todas las ideas
for idea_data in ideas:
    print(f"Creando: {idea_data['idea']['name']}")
    response = requests.post(f"{API_URL}/api/ideas/full", json=idea_data)
    
    if response.status_code == 201:
        idea_id = response.json()['id']
        print(f"  ✓ Creada con ID {idea_id}")
        
        # Analizar inmediatamente
        analysis = requests.post(f"{API_URL}/api/analyze/{idea_id}")
        score = analysis.json()
        print(f"  Score: {score['overall_score']:.1f}/100")
        print(f"  Risk-Adj EV: ${score['risk_adjusted_ev']:,.0f}\n")
    else:
        print(f"  ✗ Error: {response.text}\n")

# Ver ranking final
print("\n=== RANKING FINAL ===")
all_ideas = requests.get(f"{API_URL}/api/ideas").json()
sorted_ideas = sorted(all_ideas, 
                     key=lambda x: x['latest_score']['risk_adjusted_ev'] if x.get('latest_score') else 0, 
                     reverse=True)

for i, idea in enumerate(sorted_ideas[:10], 1):
    score = idea.get('latest_score')
    if score:
        print(f"{i}. {idea['name']}")
        print(f"   EV: ${score['risk_adjusted_ev']:,.0f} | Score: {score['overall_score']:.1f}")
```

Luego ejecuta:
```bash
python add_my_ideas.py
```

---

## 📋 Categorías Válidas

Cuando crees ideas, usa estas categorías:
- `saas` - SaaS y herramientas B2B
- `api` - APIs y SDKs
- `tool` - Herramientas para developers
- `game` - Videojuegos indie
- `comic` - Comics/mangas
- `manga` - Mangas específicamente
- `design_asset` - Assets de diseño
- `course` - Cursos y educación
- `other` - Otros

---

## 📊 Campos Clave para Mejorar Scoring

Para obtener scores más precisos, enfócate en:

**Market Data:**
- `search_volume`: Búsquedas mensuales aprox (usa Google Trends como referencia)
- `competitor_count`: ¿Cuántos competidores directos?
- `avg_competitor_rating`: Rating promedio (0-5, óptimo 4.2-4.5)

**Financial:**
- `estimated_ltv` / `estimated_cac`: El ratio debe ser ≥3 para score alto
- `estimated_churn_pct`: Menor a 5% mensual es bueno

**Technical:**
- Cada campo de complejidad es escala 1-5 (1=trivial, 5=muy complejo)
- `estimated_weeks`: Ser realista mejora el score de ejecución

---

## ❓ ¿Dudas?

**"¿Cómo sé qué valores poner?"**
→ Usa estimaciones conservadoras. Es mejor subestimar que sobreestimar.

**"¿Puedo modificar una idea después?"**
→ Sí, pero el API actual solo permite crear/eliminar. Para editar, elimina y recrea.

**"¿Los pesos son fijos?"**
→ Sí por ahora. En Phase 3 se pueden ajustar con gradient descent.

**"¿Cómo exporto los resultados?"**
→ Usa `GET /api/ideas` y copia el JSON, o ejecuta el script Python arriba.
