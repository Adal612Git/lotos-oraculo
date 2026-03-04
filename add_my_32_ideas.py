"""
LAS 32 IDEAS DE NEGOCIO - COMPLETAS
Ejecuta: python add_my_32_ideas.py
"""
import requests
import json

API_URL = "http://localhost:8000"

# ============================================
# LAS 32 IDEAS COMPLETAS
# ============================================

mis_32_ideas = [
    # ===== HERRAMIENTAS B2D (8 ideas) =====
    
    # 1. Boilerplate SaaS
    {
        "idea": {
            "name": "Boilerplate SaaS con Auth + Stripe",
            "description": "Plantilla completa de SaaS con autenticación, pagos Stripe, RBAC y panel de admin integrados en React/Node",
            "category": "tool",
            "target_market": "Desarrolladores indie y startups"
        },
        "market_data": {
            "search_volume": 12000,
            "trend_direction": "up",
            "trend_growth_pct": 25.0,
            "competitor_count": 15,
            "avg_competitor_rating": 4.3
        },
        "financial": {
            "estimated_price": 299.0,
            "pricing_model": "one-time",
            "estimated_wtp": 400.0,
            "estimated_cac": 50.0,
            "estimated_ltv": 299.0,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 149500,
            "estimated_customers_year1": 500
        },
        "technical": {
            "functional_scope": 4,
            "integrations_complexity": 4,
            "persistence_complexity": 3,
            "ui_complexity": 3,
            "infrastructure_complexity": 2,
            "estimated_weeks": 18.0,
            "has_required_skills": True
        }
    },
    
    # 2. SDK WhatsApp LATAM
    {
        "idea": {
            "name": "SDK para WhatsApp en LATAM",
            "description": "Wrapper simple para conectar apps con WhatsApp Business API, facturación y pagos locales",
            "category": "api",
            "target_market": "Startups B2B en LATAM"
        },
        "market_data": {
            "search_volume": 6000,
            "trend_direction": "up",
            "trend_growth_pct": 30.0,
            "competitor_count": 5,
            "avg_competitor_rating": 3.8
        },
        "financial": {
            "estimated_price": 49.0,
            "pricing_model": "subscription",
            "estimated_wtp": 79.0,
            "estimated_cac": 120.0,
            "estimated_ltv": 588.0,
            "estimated_churn_pct": 5.0,
            "estimated_first_year_revenue": 58800,
            "estimated_customers_year1": 100
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 5,
            "persistence_complexity": 2,
            "ui_complexity": 2,
            "infrastructure_complexity": 3,
            "estimated_weeks": 12.0,
            "has_required_skills": True
        }
    },
    
    # 3. Librería de Componentes UI Premium
    {
        "idea": {
            "name": "Librería de Componentes UI Premium",
            "description": "Botones, tablas, dashboards y flujos de onboarding premium listos para usar",
            "category": "tool",
            "target_market": "Desarrolladores React/Vue"
        },
        "market_data": {
            "search_volume": 18000,
            "trend_direction": "up",
            "trend_growth_pct": 20.0,
            "competitor_count": 25,
            "avg_competitor_rating": 4.5
        },
        "financial": {
            "estimated_price": 199.0,
            "pricing_model": "one-time",
            "estimated_wtp": 300.0,
            "estimated_cac": 40.0,
            "estimated_ltv": 199.0,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 99500,
            "estimated_customers_year1": 500
        },
        "technical": {
            "functional_scope": 4,
            "integrations_complexity": 2,
            "persistence_complexity": 1,
            "ui_complexity": 5,
            "infrastructure_complexity": 1,
            "estimated_weeks": 16.0,
            "has_required_skills": True
        }
    },
    
    # 4. CLI para Scaffolding
    {
        "idea": {
            "name": "CLI para Scaffolding y Linting",
            "description": "Herramienta de terminal para scaffolding de servicios, linting y generación de código",
            "category": "tool",
            "target_market": "Equipos de desarrollo"
        },
        "market_data": {
            "search_volume": 8000,
            "trend_direction": "flat",
            "trend_growth_pct": 10.0,
            "competitor_count": 12,
            "avg_competitor_rating": 4.1
        },
        "financial": {
            "estimated_price": 0.0,
            "pricing_model": "freemium",
            "estimated_wtp": 29.0,
            "estimated_cac": 10.0,
            "estimated_ltv": 348.0,
            "estimated_churn_pct": 8.0,
            "estimated_first_year_revenue": 34800,
            "estimated_customers_year1": 200
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 2,
            "persistence_complexity": 1,
            "ui_complexity": 1,
            "infrastructure_complexity": 1,
            "estimated_weeks": 10.0,
            "has_required_skills": True
        }
    },
    
    # 5. Tool de Análisis de Logs
    {
        "idea": {
            "name": "Visualizador Avanzado de Logs",
            "description": "Visualizador donde pegas un log caótico y te arma timeline y posible causa raíz",
            "category": "saas",
            "target_market": "DevOps y Backend Developers"
        },
        "market_data": {
            "search_volume": 5000,
            "trend_direction": "up",
            "trend_growth_pct": 18.0,
            "competitor_count": 8,
            "avg_competitor_rating": 3.9
        },
        "financial": {
            "estimated_price": 29.0,
            "pricing_model": "subscription",
            "estimated_wtp": 49.0,
            "estimated_cac": 80.0,
            "estimated_ltv": 348.0,
            "estimated_churn_pct": 6.0,
            "estimated_first_year_revenue": 52200,
            "estimated_customers_year1": 150
        },
        "technical": {
            "functional_scope": 4,
            "integrations_complexity": 3,
            "persistence_complexity": 3,
            "ui_complexity": 4,
            "infrastructure_complexity": 3,
            "estimated_weeks": 14.0,
            "has_required_skills": True
        }
    },
    
    # 6. Gestor de Variables de Entorno
    {
        "idea": {
            "name": "Gestor de Variables de Entorno",
            "description": "Gestor seguro de variables de entorno con versionado y sincronización",
            "category": "saas",
            "target_market": "Equipos de desarrollo y DevOps"
        },
        "market_data": {
            "search_volume": 4000,
            "trend_direction": "up",
            "trend_growth_pct": 22.0,
            "competitor_count": 6,
            "avg_competitor_rating": 4.2
        },
        "financial": {
            "estimated_price": 19.0,
            "pricing_model": "subscription",
            "estimated_wtp": 35.0,
            "estimated_cac": 60.0,
            "estimated_ltv": 228.0,
            "estimated_churn_pct": 5.0,
            "estimated_first_year_revenue": 34200,
            "estimated_customers_year1": 150
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 3,
            "persistence_complexity": 4,
            "ui_complexity": 3,
            "infrastructure_complexity": 4,
            "estimated_weeks": 12.0,
            "has_required_skills": True
        }
    },
    
    # 7. SaaS de Integraciones
    {
        "idea": {
            "name": "SaaS de Integraciones No-Code",
            "description": "Conectores que unan plataformas que no se hablan nativamente (Tiendanube, WooCommerce, Google Sheets, CRMs)",
            "category": "saas",
            "target_market": "Pequeños negocios ecommerce"
        },
        "market_data": {
            "search_volume": 9000,
            "trend_direction": "up",
            "trend_growth_pct": 35.0,
            "competitor_count": 10,
            "avg_competitor_rating": 4.0
        },
        "financial": {
            "estimated_price": 39.0,
            "pricing_model": "subscription",
            "estimated_wtp": 65.0,
            "estimated_cac": 100.0,
            "estimated_ltv": 468.0,
            "estimated_churn_pct": 4.0,
            "estimated_first_year_revenue": 70200,
            "estimated_customers_year1": 150
        },
        "technical": {
            "functional_scope": 4,
            "integrations_complexity": 5,
            "persistence_complexity": 3,
            "ui_complexity": 3,
            "infrastructure_complexity": 3,
            "estimated_weeks": 20.0,
            "has_required_skills": True
        }
    },
    
    # 8. Control de Versiones para Assets Creativos
    {
        "idea": {
            "name": "Control de Versiones para Assets Creativos",
            "description": "Sistema especializado en versionar archivos de arte y diseño gráfico",
            "category": "saas",
            "target_market": "Estudios de diseño y creativos"
        },
        "market_data": {
            "search_volume": 3000,
            "trend_direction": "flat",
            "trend_growth_pct": 12.0,
            "competitor_count": 7,
            "avg_competitor_rating": 3.7
        },
        "financial": {
            "estimated_price": 49.0,
            "pricing_model": "subscription",
            "estimated_wtp": 85.0,
            "estimated_cac": 120.0,
            "estimated_ltv": 588.0,
            "estimated_churn_pct": 6.0,
            "estimated_first_year_revenue": 44100,
            "estimated_customers_year1": 75
        },
        "technical": {
            "functional_scope": 4,
            "integrations_complexity": 2,
            "persistence_complexity": 5,
            "ui_complexity": 4,
            "infrastructure_complexity": 4,
            "estimated_weeks": 18.0,
            "has_required_skills": True
        }
    },
    
    # ===== MICRO-SAAS B2B (6 ideas) =====
    
    # 9. WhatsApp Catalog + Checkout
    {
        "idea": {
            "name": "WhatsApp Catalog + Checkout",
            "description": "Sistema simple de pedidos, catálogo y carrito integrado al WhatsApp",
            "category": "saas",
            "target_market": "Restaurantes y tiendas pequeñas LATAM"
        },
        "market_data": {
            "search_volume": 8000,
            "trend_direction": "up",
            "trend_growth_pct": 40.0,
            "competitor_count": 8,
            "avg_competitor_rating": 3.9
        },
        "financial": {
            "estimated_price": 29.0,
            "pricing_model": "subscription",
            "estimated_wtp": 50.0,
            "estimated_cac": 80.0,
            "estimated_ltv": 348.0,
            "estimated_churn_pct": 7.0,
            "estimated_first_year_revenue": 52200,
            "estimated_customers_year1": 150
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
    
    # 10. Agenda + Recordatorios
    {
        "idea": {
            "name": "Sistema de Reservas con Recordatorios",
            "description": "Agenda online con recordatorios vía WhatsApp/email para doctores, dentistas y barberías",
            "category": "saas",
            "target_market": "Servicios profesionales locales"
        },
        "market_data": {
            "search_volume": 12000,
            "trend_direction": "up",
            "trend_growth_pct": 28.0,
            "competitor_count": 20,
            "avg_competitor_rating": 4.2
        },
        "financial": {
            "estimated_price": 39.0,
            "pricing_model": "subscription",
            "estimated_wtp": 65.0,
            "estimated_cac": 90.0,
            "estimated_ltv": 468.0,
            "estimated_churn_pct": 5.0,
            "estimated_first_year_revenue": 70200,
            "estimated_customers_year1": 150
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 3,
            "persistence_complexity": 2,
            "ui_complexity": 3,
            "infrastructure_complexity": 2,
            "estimated_weeks": 12.0,
            "has_required_skills": True
        }
    },
    
    # 11. Sistema de Cotizaciones
    {
        "idea": {
            "name": "Generador Automatizado de Cotizaciones",
            "description": "Generador de cotizaciones en PDF con firmas y seguimiento para constructoras e instaladores",
            "category": "saas",
            "target_market": "Constructoras y servicios B2B"
        },
        "market_data": {
            "search_volume": 5000,
            "trend_direction": "flat",
            "trend_growth_pct": 15.0,
            "competitor_count": 12,
            "avg_competitor_rating": 3.8
        },
        "financial": {
            "estimated_price": 49.0,
            "pricing_model": "subscription",
            "estimated_wtp": 80.0,
            "estimated_cac": 100.0,
            "estimated_ltv": 588.0,
            "estimated_churn_pct": 4.0,
            "estimated_first_year_revenue": 58800,
            "estimated_customers_year1": 100
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 2,
            "persistence_complexity": 2,
            "ui_complexity": 3,
            "infrastructure_complexity": 2,
            "estimated_weeks": 10.0,
            "has_required_skills": True
        }
    },
    
    # 12. Generador de Facturas SAT
    {
        "idea": {
            "name": "Generador de Facturas SAT Simplificado",
            "description": "Lo mínimo indispensable para facturación en México sin complejidad",
            "category": "saas",
            "target_market": "Freelancers y pequeños negocios México"
        },
        "market_data": {
            "search_volume": 15000,
            "trend_direction": "up",
            "trend_growth_pct": 25.0,
            "competitor_count": 18,
            "avg_competitor_rating": 3.5
        },
        "financial": {
            "estimated_price": 19.0,
            "pricing_model": "subscription",
            "estimated_wtp": 35.0,
            "estimated_cac": 50.0,
            "estimated_ltv": 228.0,
            "estimated_churn_pct": 6.0,
            "estimated_first_year_revenue": 45600,
            "estimated_customers_year1": 200
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 4,
            "persistence_complexity": 2,
            "ui_complexity": 2,
            "infrastructure_complexity": 2,
            "estimated_weeks": 16.0,
            "has_required_skills": True
        }
    },
    
    # 13. Panel de Cobranza Amable
    {
        "idea": {
            "name": "Panel de Cobranza Amable",
            "description": "Mensajes de cobro programados, control de estados y links de pago automáticos",
            "category": "saas",
            "target_market": "Freelancers y agencias"
        },
        "market_data": {
            "search_volume": 3000,
            "trend_direction": "up",
            "trend_growth_pct": 20.0,
            "competitor_count": 5,
            "avg_competitor_rating": 3.6
        },
        "financial": {
            "estimated_price": 29.0,
            "pricing_model": "subscription",
            "estimated_wtp": 50.0,
            "estimated_cac": 70.0,
            "estimated_ltv": 348.0,
            "estimated_churn_pct": 5.0,
            "estimated_first_year_revenue": 34800,
            "estimated_customers_year1": 100
        },
        "technical": {
            "functional_scope": 2,
            "integrations_complexity": 3,
            "persistence_complexity": 2,
            "ui_complexity": 2,
            "infrastructure_complexity": 2,
            "estimated_weeks": 8.0,
            "has_required_skills": True
        }
    },
    
    # 14. Monitoreo de Uptime
    {
        "idea": {
            "name": "Monitoreo de Uptime Económico",
            "description": "Alertas ultra simples y baratas para saber si un sitio o endpoint se cayó",
            "category": "saas",
            "target_market": "Desarrolladores y pequeños negocios"
        },
        "market_data": {
            "search_volume": 7000,
            "trend_direction": "flat",
            "trend_growth_pct": 10.0,
            "competitor_count": 15,
            "avg_competitor_rating": 4.4
        },
        "financial": {
            "estimated_price": 9.0,
            "pricing_model": "subscription",
            "estimated_wtp": 19.0,
            "estimated_cac": 30.0,
            "estimated_ltv": 108.0,
            "estimated_churn_pct": 4.0,
            "estimated_first_year_revenue": 21600,
            "estimated_customers_year1": 200
        },
        "technical": {
            "functional_scope": 2,
            "integrations_complexity": 2,
            "persistence_complexity": 2,
            "ui_complexity": 2,
            "infrastructure_complexity": 3,
            "estimated_weeks": 6.0,
            "has_required_skills": True
        }
    },
    
    # ===== PRODUCTOS DE DATOS (4 ideas) =====
    
    # 15. Dataset de Precios y Competencia
    {
        "idea": {
            "name": "Dataset de Precios y Competencia",
            "description": "Mapa del mercado actualizado mensualmente vendido como suscripción",
            "category": "api",
            "target_market": "Startups y equipos de producto"
        },
        "market_data": {
            "search_volume": 2000,
            "trend_direction": "up",
            "trend_growth_pct": 30.0,
            "competitor_count": 3,
            "avg_competitor_rating": 4.0
        },
        "financial": {
            "estimated_price": 99.0,
            "pricing_model": "subscription",
            "estimated_wtp": 150.0,
            "estimated_cac": 200.0,
            "estimated_ltv": 1188.0,
            "estimated_churn_pct": 3.0,
            "estimated_first_year_revenue": 59400,
            "estimated_customers_year1": 50
        },
        "technical": {
            "functional_scope": 4,
            "integrations_complexity": 3,
            "persistence_complexity": 4,
            "ui_complexity": 3,
            "infrastructure_complexity": 4,
            "estimated_weeks": 20.0,
            "has_required_skills": True
        }
    },
    
    # 16. Radar de Licitaciones
    {
        "idea": {
            "name": "Radar de Licitaciones Públicas",
            "description": "Alertas, resúmenes y scoring de oportunidades públicas o legales",
            "category": "saas",
            "target_market": "Empresas B2G y consultoras"
        },
        "market_data": {
            "search_volume": 4000,
            "trend_direction": "flat",
            "trend_growth_pct": 8.0,
            "competitor_count": 6,
            "avg_competitor_rating": 3.5
        },
        "financial": {
            "estimated_price": 149.0,
            "pricing_model": "subscription",
            "estimated_wtp": 250.0,
            "estimated_cac": 300.0,
            "estimated_ltv": 1788.0,
            "estimated_churn_pct": 4.0,
            "estimated_first_year_revenue": 89400,
            "estimated_customers_year1": 50
        },
        "technical": {
            "functional_scope": 4,
            "integrations_complexity": 4,
            "persistence_complexity": 4,
            "ui_complexity": 3,
            "infrastructure_complexity": 3,
            "estimated_weeks": 18.0,
            "has_required_skills": True
        }
    },
    
    # 17. Índice de Sueldos Tech
    {
        "idea": {
            "name": "Índice de Sueldos y Tecnologías",
            "description": "Scraping de vacantes B2B vendido como reporte o API",
            "category": "api",
            "target_market": "Recruiters y equipos de HR"
        },
        "market_data": {
            "search_volume": 3000,
            "trend_direction": "up",
            "trend_growth_pct": 18.0,
            "competitor_count": 4,
            "avg_competitor_rating": 3.9
        },
        "financial": {
            "estimated_price": 79.0,
            "pricing_model": "subscription",
            "estimated_wtp": 120.0,
            "estimated_cac": 150.0,
            "estimated_ltv": 948.0,
            "estimated_churn_pct": 5.0,
            "estimated_first_year_revenue": 47400,
            "estimated_customers_year1": 50
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 3,
            "persistence_complexity": 3,
            "ui_complexity": 2,
            "infrastructure_complexity": 3,
            "estimated_weeks": 14.0,
            "has_required_skills": True
        }
    },
    
    # 18. Market Forge / Oráculo as a Service
    {
        "idea": {
            "name": "El Oráculo as a Service",
            "description": "Vender acceso a la herramienta de inteligencia de mercado",
            "category": "saas",
            "target_market": "Emprendedores y founders"
        },
        "market_data": {
            "search_volume": 1000,
            "trend_direction": "up",
            "trend_growth_pct": 45.0,
            "competitor_count": 2,
            "avg_competitor_rating": 3.8
        },
        "financial": {
            "estimated_price": 49.0,
            "pricing_model": "subscription",
            "estimated_wtp": 80.0,
            "estimated_cac": 100.0,
            "estimated_ltv": 588.0,
            "estimated_churn_pct": 6.0,
            "estimated_first_year_revenue": 29400,
            "estimated_customers_year1": 50
        },
        "technical": {
            "functional_scope": 4,
            "integrations_complexity": 2,
            "persistence_complexity": 3,
            "ui_complexity": 4,
            "infrastructure_complexity": 2,
            "estimated_weeks": 8.0,
            "has_required_skills": True
        }
    },
    
    # ===== IP CREATIVA (4 ideas) =====
    
    # 19. Videojuego Indie con DLCs
    {
        "idea": {
            "name": "Videojuego Indie con DLCs",
            "description": "Juego pequeño con loops adictivos y monetización vía DLCs o cosméticos",
            "category": "game",
            "target_market": "Gamers Steam/Epic"
        },
        "market_data": {
            "search_volume": 20000,
            "trend_direction": "up",
            "trend_growth_pct": 15.0,
            "competitor_count": 5000,
            "avg_competitor_rating": 3.5
        },
        "financial": {
            "estimated_price": 14.99,
            "pricing_model": "one-time",
            "estimated_wtp": 20.0,
            "estimated_cac": 2.0,
            "estimated_ltv": 24.99,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 74950,
            "estimated_customers_year1": 5000
        },
        "technical": {
            "functional_scope": 5,
            "integrations_complexity": 3,
            "persistence_complexity": 3,
            "ui_complexity": 5,
            "infrastructure_complexity": 2,
            "estimated_weeks": 40.0,
            "has_required_skills": False
        }
    },
    
    # 20. Manga en Webtoon
    {
        "idea": {
            "name": "Manga/Webcomic en Webtoon",
            "description": "Publicación en plataformas como Webtoon o Tappytoon",
            "category": "comic",
            "target_market": "Lectores de manga/cómic digital"
        },
        "market_data": {
            "search_volume": 10000,
            "trend_direction": "up",
            "trend_growth_pct": 25.0,
            "competitor_count": 10000,
            "avg_competitor_rating": 3.8
        },
        "financial": {
            "estimated_price": 0.99,
            "pricing_model": "subscription",
            "estimated_wtp": 3.0,
            "estimated_cac": 0.5,
            "estimated_ltv": 35.64,
            "estimated_churn_pct": 10.0,
            "estimated_first_year_revenue": 17820,
            "estimated_customers_year1": 1500
        },
        "technical": {
            "functional_scope": 2,
            "integrations_complexity": 1,
            "persistence_complexity": 1,
            "ui_complexity": 5,
            "infrastructure_complexity": 1,
            "estimated_weeks": 52.0,
            "has_required_skills": False
        }
    },
    
    # 21. Webcomic + Patreon
    {
        "idea": {
            "name": "Webcomic Serializado con Patreon",
            "description": "Historias por entregas monetizadas vía Patreon y Artbooks",
            "category": "comic",
            "target_market": "Fans de ficción serializada"
        },
        "market_data": {
            "search_volume": 5000,
            "trend_direction": "flat",
            "trend_growth_pct": 12.0,
            "competitor_count": 5000,
            "avg_competitor_rating": 3.6
        },
        "financial": {
            "estimated_price": 5.0,
            "pricing_model": "subscription",
            "estimated_wtp": 10.0,
            "estimated_cac": 2.0,
            "estimated_ltv": 180.0,
            "estimated_churn_pct": 8.0,
            "estimated_first_year_revenue": 18000,
            "estimated_customers_year1": 300
        },
        "technical": {
            "functional_scope": 2,
            "integrations_complexity": 1,
            "persistence_complexity": 1,
            "ui_complexity": 4,
            "infrastructure_complexity": 1,
            "estimated_weeks": 26.0,
            "has_required_skills": False
        }
    },
    
    # 22. Soundtrack con Suno AI
    {
        "idea": {
            "name": "Bandas Sonoras Generadas con IA",
            "description": "Soundtracks originales generados con Suno AI para videojuegos indie",
            "category": "design_asset",
            "target_market": "Desarrolladores de juegos indie"
        },
        "market_data": {
            "search_volume": 2000,
            "trend_direction": "up",
            "trend_growth_pct": 50.0,
            "competitor_count": 50,
            "avg_competitor_rating": 3.5
        },
        "financial": {
            "estimated_price": 99.0,
            "pricing_model": "one-time",
            "estimated_wtp": 150.0,
            "estimated_cac": 30.0,
            "estimated_ltv": 99.0,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 19800,
            "estimated_customers_year1": 200
        },
        "technical": {
            "functional_scope": 2,
            "integrations_complexity": 2,
            "persistence_complexity": 1,
            "ui_complexity": 2,
            "infrastructure_complexity": 1,
            "estimated_weeks": 8.0,
            "has_required_skills": False
        }
    },
    
    # ===== ASSETS DIGITALES (2 ideas) =====
    
    # 23. Bundle de Íconos/Ilustraciones 3D
    {
        "idea": {
            "name": "Bundle de Íconos e Ilustraciones 3D",
            "description": "Bundles de íconos, ilustraciones 3D y mockups para Figma/Sketch",
            "category": "design_asset",
            "target_market": "Diseñadores UI/UX"
        },
        "market_data": {
            "search_volume": 15000,
            "trend_direction": "up",
            "trend_growth_pct": 22.0,
            "competitor_count": 100,
            "avg_competitor_rating": 4.4
        },
        "financial": {
            "estimated_price": 49.0,
            "pricing_model": "one-time",
            "estimated_wtp": 79.0,
            "estimated_cac": 20.0,
            "estimated_ltv": 49.0,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 49000,
            "estimated_customers_year1": 1000
        },
        "technical": {
            "functional_scope": 2,
            "integrations_complexity": 1,
            "persistence_complexity": 1,
            "ui_complexity": 5,
            "infrastructure_complexity": 1,
            "estimated_weeks": 12.0,
            "has_required_skills": False
        }
    },
    
    # 24. Tema WordPress Premium
    {
        "idea": {
            "name": "Tema WordPress Premium y Optimizado",
            "description": "Plantilla visualmente impactante y optimizada para SEO",
            "category": "design_asset",
            "target_market": "Dueños de blogs y pequeños negocios"
        },
        "market_data": {
            "search_volume": 25000,
            "trend_direction": "flat",
            "trend_growth_pct": 5.0,
            "competitor_count": 500,
            "avg_competitor_rating": 4.3
        },
        "financial": {
            "estimated_price": 59.0,
            "pricing_model": "one-time",
            "estimated_wtp": 89.0,
            "estimated_cac": 25.0,
            "estimated_ltv": 59.0,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 88500,
            "estimated_customers_year1": 1500
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 2,
            "persistence_complexity": 1,
            "ui_complexity": 4,
            "infrastructure_complexity": 1,
            "estimated_weeks": 10.0,
            "has_required_skills": True
        }
    },
    
    # ===== CONTENIDO & SERVICIOS (8 ideas) =====
    
    # 25. Bootcamp Técnico
    {
        "idea": {
            "name": "Bootcamp Hiperespecífico 2-4h",
            "description": "Curso corto sobre performance, scrapers, testing o DX",
            "category": "course",
            "target_market": "Desarrolladores junior y mid-level"
        },
        "market_data": {
            "search_volume": 8000,
            "trend_direction": "up",
            "trend_growth_pct": 20.0,
            "competitor_count": 200,
            "avg_competitor_rating": 4.1
        },
        "financial": {
            "estimated_price": 49.0,
            "pricing_model": "one-time",
            "estimated_wtp": 79.0,
            "estimated_cac": 15.0,
            "estimated_ltv": 49.0,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 49000,
            "estimated_customers_year1": 1000
        },
        "technical": {
            "functional_scope": 2,
            "integrations_complexity": 1,
            "persistence_complexity": 1,
            "ui_complexity": 2,
            "infrastructure_complexity": 1,
            "estimated_weeks": 6.0,
            "has_required_skills": True
        }
    },
    
    # 26. Libro "20 Proyectos Reales"
    {
        "idea": {
            "name": "Libro: 20 Proyectos Reales en X Tech",
            "description": "Libro técnico tipo 'De empleado a founder' con proyectos hands-on",
            "category": "course",
            "target_market": "Desarrolladores autodidactas"
        },
        "market_data": {
            "search_volume": 5000,
            "trend_direction": "flat",
            "trend_growth_pct": 10.0,
            "competitor_count": 1000,
            "avg_competitor_rating": 4.2
        },
        "financial": {
            "estimated_price": 29.0,
            "pricing_model": "one-time",
            "estimated_wtp": 45.0,
            "estimated_cac": 10.0,
            "estimated_ltv": 29.0,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 29000,
            "estimated_customers_year1": 1000
        },
        "technical": {
            "functional_scope": 1,
            "integrations_complexity": 1,
            "persistence_complexity": 1,
            "ui_complexity": 1,
            "infrastructure_complexity": 1,
            "estimated_weeks": 20.0,
            "has_required_skills": True
        }
    },
    
    # 27. Newsletter Premium
    {
        "idea": {
            "name": "Newsletter Premium con Hallazgos de Mercado",
            "description": "Boletín con insights de mercado y oportunidades tech",
            "category": "other",
            "target_market": "Emprendedores tech y founders"
        },
        "market_data": {
            "search_volume": 3000,
            "trend_direction": "up",
            "trend_growth_pct": 30.0,
            "competitor_count": 500,
            "avg_competitor_rating": 3.9
        },
        "financial": {
            "estimated_price": 9.0,
            "pricing_model": "subscription",
            "estimated_wtp": 19.0,
            "estimated_cac": 20.0,
            "estimated_ltv": 108.0,
            "estimated_churn_pct": 8.0,
            "estimated_first_year_revenue": 10800,
            "estimated_customers_year1": 100
        },
        "technical": {
            "functional_scope": 1,
            "integrations_complexity": 1,
            "persistence_complexity": 1,
            "ui_complexity": 1,
            "infrastructure_complexity": 1,
            "estimated_weeks": 2.0,
            "has_required_skills": True
        }
    },
    
    # 28. Comunidad de Pago Discord
    {
        "idea": {
            "name": "Comunidad Premium en Discord/Slack",
            "description": "Club con membresía para code reviews y mentorías",
            "category": "other",
            "target_market": "Devs junior buscando mentoría"
        },
        "market_data": {
            "search_volume": 4000,
            "trend_direction": "up",
            "trend_growth_pct": 35.0,
            "competitor_count": 50,
            "avg_competitor_rating": 4.0
        },
        "financial": {
            "estimated_price": 29.0,
            "pricing_model": "subscription",
            "estimated_wtp": 50.0,
            "estimated_cac": 40.0,
            "estimated_ltv": 348.0,
            "estimated_churn_pct": 10.0,
            "estimated_first_year_revenue": 34800,
            "estimated_customers_year1": 100
        },
        "technical": {
            "functional_scope": 1,
            "integrations_complexity": 1,
            "persistence_complexity": 1,
            "ui_complexity": 1,
            "infrastructure_complexity": 1,
            "estimated_weeks": 4.0,
            "has_required_skills": True
        }
    },
    
    # 29. Auditoría de Código
    {
        "idea": {
            "name": "Auditoría de Código ($499 fijo)",
            "description": "Paquete fijo por analizar rendimiento y seguridad con reporte",
            "category": "other",
            "target_market": "Startups y equipos pequeños"
        },
        "market_data": {
            "search_volume": 2000,
            "trend_direction": "flat",
            "trend_growth_pct": 12.0,
            "competitor_count": 100,
            "avg_competitor_rating": 4.3
        },
        "financial": {
            "estimated_price": 499.0,
            "pricing_model": "one-time",
            "estimated_wtp": 800.0,
            "estimated_cac": 150.0,
            "estimated_ltv": 499.0,
            "estimated_churn_pct": 0.0,
            "estimated_first_year_revenue": 24950,
            "estimated_customers_year1": 50
        },
        "technical": {
            "functional_scope": 2,
            "integrations_complexity": 1,
            "persistence_complexity": 1,
            "ui_complexity": 1,
            "infrastructure_complexity": 1,
            "estimated_weeks": 1.0,
            "has_required_skills": True
        }
    },
    
    # 30. Soporte Retainer Mensual
    {
        "idea": {
            "name": "Soporte Retainer Mensual",
            "description": "Cuota mensual fija por mantener, respaldar y actualizar sistemas web",
            "category": "other",
            "target_market": "Negocios con sitios legacy"
        },
        "market_data": {
            "search_volume": 3000,
            "trend_direction": "flat",
            "trend_growth_pct": 8.0,
            "competitor_count": 200,
            "avg_competitor_rating": 4.1
        },
        "financial": {
            "estimated_price": 299.0,
            "pricing_model": "subscription",
            "estimated_wtp": 500.0,
            "estimated_cac": 200.0,
            "estimated_ltv": 3588.0,
            "estimated_churn_pct": 3.0,
            "estimated_first_year_revenue": 89700,
            "estimated_customers_year1": 25
        },
        "technical": {
            "functional_scope": 3,
            "integrations_complexity": 2,
            "persistence_complexity": 2,
            "ui_complexity": 2,
            "infrastructure_complexity": 2,
            "estimated_weeks": 1.0,
            "has_required_skills": True
        }
    },
    
    # 31. Fintech Propia
    {
        "idea": {
            "name": "Fintech de Nicho (ej. pagos gig economy)",
            "description": "Fintech enfocada en un problema específico de pagos o crédito",
            "category": "saas",
            "target_market": "Freelancers o gig workers"
        },
        "market_data": {
            "search_volume": 5000,
            "trend_direction": "up",
            "trend_growth_pct": 40.0,
            "competitor_count": 20,
            "avg_competitor_rating": 3.8
        },
        "financial": {
            "estimated_price": 0.0,
            "pricing_model": "freemium",
            "estimated_wtp": 9.0,
            "estimated_cac": 50.0,
            "estimated_ltv": 108.0,
            "estimated_churn_pct": 5.0,
            "estimated_first_year_revenue": 108000,
            "estimated_customers_year1": 1000
        },
        "technical": {
            "functional_scope": 5,
            "integrations_complexity": 5,
            "persistence_complexity": 5,
            "ui_complexity": 4,
            "infrastructure_complexity": 5,
            "estimated_weeks": 52.0,
            "has_required_skills": False
        }
    },
    
    # 32. Marketplace de Nicho
    {
        "idea": {
            "name": "Marketplace de Servicios de Nicho",
            "description": "Marketplace tipo 'Uber de X' para servicios hiperespecíficos",
            "category": "saas",
            "target_market": "Proveedores y clientes de servicios locales"
        },
        "market_data": {
            "search_volume": 8000,
            "trend_direction": "up",
            "trend_growth_pct": 25.0,
            "competitor_count": 30,
            "avg_competitor_rating": 3.7
        },
        "financial": {
            "estimated_price": 0.0,
            "pricing_model": "freemium",
            "estimated_wtp": 0.0,
            "estimated_cac": 30.0,
            "estimated_ltv": 120.0,
            "estimated_churn_pct": 15.0,
            "estimated_first_year_revenue": 120000,
            "estimated_customers_year1": 1000
        },
        "technical": {
            "functional_scope": 5,
            "integrations_complexity": 4,
            "persistence_complexity": 4,
            "ui_complexity": 5,
            "infrastructure_complexity": 4,
            "estimated_weeks": 40.0,
            "has_required_skills": True
        }
    }
]

# ============================================
# SCRIPT - No modifiques esto
# ============================================

def create_and_analyze_ideas(ideas_list):
    results = []
    
    print(f"\n{'='*60}")
    print(f"Creando y analizando {len(ideas_list)} ideas...")
    print(f"{'='*60}\n")
    
    for i, idea_data in enumerate(ideas_list, 1):
        idea_name = idea_data['idea']['name']
        print(f"[{i}/{len(ideas_list)}] {idea_name}")
        
        try:
            # Crear idea
            response = requests.post(f"{API_URL}/api/ideas/full", json=idea_data)
            response.raise_for_status()
            
            idea_id = response.json()['id']
            print(f"  [OK] Creada con ID {idea_id}")
            
            # Analizar
            analysis_response = requests.post(f"{API_URL}/api/analyze/{idea_id}")
            analysis_response.raise_for_status()
            
            score = analysis_response.json()
            results.append({
                'id': idea_id,
                'name': idea_name,
                'category': idea_data['idea']['category'],
                'score': score
            })
            
            print(f"  Market: {score['market_score']:.1f} | Financial: {score['financial_score']:.1f} | Execution: {score['execution_score']:.1f}")
            print(f"  OVERALL: {score['overall_score']:.1f}/100")
            print(f"  Risk-Adj EV: ${score['risk_adjusted_ev']:,.0f}\n")
            
        except requests.exceptions.HTTPError as e:
            print(f"  [ERROR] {e.response.text}\n")
        except Exception as e:
            print(f"  [ERROR] {e}\n")
    
    return results

def show_ranking(results):
    print(f"\n{'='*60}")
    print("RANKING FINAL - Por Risk-Adjusted Expected Value")
    print(f"{'='*60}\n")
    
    sorted_results = sorted(results, key=lambda x: x['score']['risk_adjusted_ev'], reverse=True)
    
    for i, item in enumerate(sorted_results, 1):
        score = item['score']
        print(f"{i:2d}. {item['name']}")
        print(f"    Category: {item['category']}")
        print(f"    Overall Score: {score['overall_score']:.1f}/100")
        print(f"    Risk-Adj EV: ${score['risk_adjusted_ev']:,.0f}")
        print(f"    Risk: {score['risk_factor']:.2f}")
        print()
    
    # Top 3 recommendations
    print(f"{'='*60}")
    print("TOP 3 RECOMENDACIONES")
    print(f"{'='*60}\n")
    
    for i, item in enumerate(sorted_results[:3], 1):
        score = item['score']
        print(f"{i}. {item['name']}")
        print(f"   → Potencial: ${score['risk_adjusted_ev']:,.0f}")
        print(f"   → Score: {score['overall_score']:.1f}/100")
        print(f"   → Razón: {'Alto retorno, bajo riesgo' if score['risk_factor'] < 0.3 else 'Buen balance riesgo/retorno'}")
        print()

if __name__ == "__main__":
    # Verificar que el API esté corriendo
    try:
        health = requests.get(f"{API_URL}/")
        print(f"[OK] API conectado: {health.json()['service']}\n")
    except:
        print("[ERROR] No se puede conectar al API. ¿Está corriendo?")
        print("Ejecuta: .\\start_api.bat")
        exit(1)
    
    # Procesar ideas
    results = create_and_analyze_ideas(mis_32_ideas)
    
    # Mostrar ranking
    if results:
        show_ranking(results)
        
        # Guardar resultados
        with open('ranking_ideas.json', 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"[OK] Resultados guardados en ranking_ideas.json")
    else:
        print("[WARNING] No se pudo procesar ninguna idea")
