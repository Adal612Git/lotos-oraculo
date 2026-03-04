// ==========================================
// CONFIG & STATE
// ==========================================
const API_URL = 'http://localhost:8000';

let allIdeas = [];
let currentSort = 'risk_adjusted_ev';
let selectedCategory = 'all';
let radarChart = null;
let barChart = null;

// ==========================================
// INITIALIZATION
// ==========================================
document.addEventListener('DOMContentLoaded', () => {
    initTabs();
    refreshData();
});

function initTabs() {
    const tabs = document.querySelectorAll('.tab');
    const tabContents = document.querySelectorAll('.tab-content');

    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            const targetTab = tab.dataset.tab;

            // Update active tab
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            // Update active content
            tabContents.forEach(content => {
                content.classList.remove('active');
                if (content.id === targetTab) {
                    content.classList.add('active');
                }
            });
        });
    });
}

// ==========================================
// DATA FETCHING
// ==========================================
async function refreshData() {
    showLoading(true);
    try {
        const response = await fetch(`${API_URL}/api/ideas`);
        if (!response.ok) throw new Error('Failed to fetch ideas');

        allIdeas = await response.json();

        // Fetch analysis for each idea if not present
        for (let idea of allIdeas) {
            if (!idea.latest_score) {
                try {
                    const analysisResponse = await fetch(`${API_URL}/api/analyze/${idea.id}`, {
                        method: 'POST'
                    });
                    if (analysisResponse.ok) {
                        idea.latest_score = await analysisResponse.json();
                    }
                } catch (e) {
                    console.warn(`Could not analyze idea ${idea.id}:`, e);
                }
            }
        }

        updateUI();
    } catch (error) {
        console.error('Error fetching data:', error);
        showError('No se pudo conectar con el API. ¿Está corriendo el backend?');
    } finally {
        showLoading(false);
    }
}

function updateUI() {
    updateHeaderStats();
    updateTopIdeas();
    updateCategoryFilters();
    updateIdeasGrid();
    updateRankingTable();
    updateCompareCheckboxes();
}

// ==========================================
// HEADER STATS
// ==========================================
function updateHeaderStats() {
    const ideasWithScores = allIdeas.filter(idea => idea.latest_score);

    document.getElementById('totalIdeas').textContent = allIdeas.length;

    if (ideasWithScores.length > 0) {
        const avgScore = ideasWithScores.reduce((sum, idea) =>
            sum + idea.latest_score.overall_score, 0) / ideasWithScores.length;
        document.getElementById('avgScore').textContent = avgScore.toFixed(1);

        const totalEV = ideasWithScores.reduce((sum, idea) =>
            sum + idea.latest_score.risk_adjusted_ev, 0);
        document.getElementById('totalEV').textContent = formatCurrency(totalEV);
    } else {
        document.getElementById('avgScore').textContent = '0';
        document.getElementById('totalEV').textContent = '$0';
    }
}

// ==========================================
// TOP IDEAS SECTION
// ==========================================
function updateTopIdeas() {
    const ideasWithScores = allIdeas.filter(idea => idea.latest_score);
    const sorted = [...ideasWithScores].sort((a, b) =>
        b.latest_score.risk_adjusted_ev - a.latest_score.risk_adjusted_ev
    );
    const top3 = sorted.slice(0, 3);

    const container = document.getElementById('topIdeasGrid');
    container.innerHTML = '';

    const medals = ['🥇', '🥈', '🥉'];

    top3.forEach((idea, index) => {
        const card = document.createElement('div');
        card.className = 'top-idea-card';
        card.innerHTML = `
            <div class="top-idea-rank">${medals[index]}</div>
            <h4>${idea.name}</h4>
            <div class="top-idea-score">${idea.latest_score.overall_score.toFixed(1)}/100</div>
            <div class="top-idea-ev">${formatCurrency(idea.latest_score.risk_adjusted_ev)}</div>
            <span class="top-idea-category">${getCategoryLabel(idea.category)}</span>
            <div style="margin-top: 1rem; font-size: 0.85rem; color: var(--text-secondary);">
                Market: ${idea.latest_score.market_score.toFixed(1)} | 
                Financial: ${idea.latest_score.financial_score.toFixed(1)} | 
                Execution: ${idea.latest_score.execution_score.toFixed(1)}
            </div>
        `;
        container.appendChild(card);
    });
}

// ==========================================
// CATEGORY FILTERS
// ==========================================
function updateCategoryFilters() {
    const categories = [...new Set(allIdeas.map(idea => idea.category))];
    const container = document.getElementById('categoryFilters');

    container.innerHTML = `
        <button class="category-filter active" onclick="filterByCategory('all')">
            Todas (${allIdeas.length})
        </button>
    `;

    categories.forEach(cat => {
        const count = allIdeas.filter(idea => idea.category === cat).length;
        const button = document.createElement('button');
        button.className = 'category-filter';
        button.textContent = `${getCategoryLabel(cat)} (${count})`;
        button.onclick = () => filterByCategory(cat);
        container.appendChild(button);
    });
}

function filterByCategory(category) {
    selectedCategory = category;

    // Update active button
    document.querySelectorAll('.category-filter').forEach(btn => {
        btn.classList.remove('active');
        if ((category === 'all' && btn.textContent.startsWith('Todas')) ||
            btn.textContent.includes(getCategoryLabel(category))) {
            btn.classList.add('active');
        }
    });

    updateIdeasGrid();
}

// ==========================================
// IDEAS GRID
// ==========================================
function updateIdeasGrid() {
    const filtered = selectedCategory === 'all'
        ? allIdeas
        : allIdeas.filter(idea => idea.category === selectedCategory);

    const container = document.getElementById('ideasGrid');
    container.innerHTML = '';

    filtered.forEach(idea => {
        const card = document.createElement('div');
        card.className = 'idea-card';

        if (idea.latest_score) {
            const insights = generateIdeaInsights(idea, idea.latest_score);

            card.innerHTML = `
                <div class="idea-card-header">
                    <h4>${idea.name}</h4>
                    <span class="idea-score-badge">${idea.latest_score.overall_score.toFixed(1)}</span>
                </div>
                <div style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 0.5rem;">
                    ${getCategoryLabel(idea.category)}
                </div>
                
                <!-- Health Check -->
                <div style="background: rgba(0,0,0,0.3); padding: 0.75rem; border-radius: 8px; margin: 0.75rem 0; border-left: 3px solid ${insights.healthColor};">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                        <span style="font-weight: 600; font-size: 0.9rem;">${insights.healthIcon} ${insights.healthStatus}</span>
                        <span style="color: ${insights.healthColor}; font-weight: 700; font-size: 0.85rem;">${insights.goNoGo}</span>
                    </div>
                    <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 0.25rem;">
                        ${insights.conditions.join(' • ')}
                    </div>
                </div>
                
                <div class="idea-metrics">
                    <div class="metric">
                        <span class="metric-label">Mercado</span>
                        <span class="metric-value">${idea.latest_score.market_score.toFixed(1)}</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Financiero</span>
                        <span class="metric-value">${idea.latest_score.financial_score.toFixed(1)}</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Ejecución</span>
                        <span class="metric-value">${idea.latest_score.execution_score.toFixed(1)}</span>
                    </div>
                </div>
                
                <!-- Recommendations -->
                <details style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid var(--border-color);">
                    <summary style="font-size: 0.85rem; font-weight: 600; color: var(--accent-cyan); cursor: pointer; margin-bottom: 0.5rem;">
                        💡 Recomendaciones & Próximos Pasos
                    </summary>
                    <div style="padding-left: 0.5rem; margin-top: 0.75rem;">
                        <div style="font-size: 0.8rem; color: var(--text-secondary); margin-bottom: 0.5rem;">
                            <strong style="color: var(--text-primary);">Cómo mejorar:</strong>
                        </div>
                        <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.75rem; color: var(--text-secondary); line-height: 1.6;">
                            ${insights.recommendations.map(rec => `<li>${rec}</li>`).join('')}
                        </ul>
                        
                        <div style="margin-top: 0.75rem; padding: 0.5rem; background: rgba(0,240,255,0.1); border-radius: 6px; border-left: 3px solid var(--accent-cyan);">
                            <div style="font-size: 0.75rem; font-weight: 600; color: var(--accent-cyan); margin-bottom: 0.25rem;">
                                📋 Decisión: ${insights.decision}
                            </div>
                            <div style="font-size: 0.7rem; color: var(--text-muted); white-space: pre-line;">
                                ${insights.nextStep}
                            </div>
                        </div>
                    </div>
                </details>
                
                <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid var(--border-color);">
                    <div style="font-size: 0.9rem; color: var(--success); font-weight: 600;">
                        ${formatCurrency(idea.latest_score.risk_adjusted_ev)}
                    </div>
                    <div style="font-size: 0.75rem; color: var(--text-muted);">
                        Risk-Adjusted Expected Value
                    </div>
                </div>
            `;
        } else {
            card.innerHTML = `
                <h4>${idea.name}</h4>
                <div style="color: var(--text-muted); font-size: 0.85rem;">
                    Sin análisis disponible
                </div>
            `;
        }

        container.appendChild(card);
    });
}

// ==========================================
// RANKING TABLE
// ==========================================
function sortIdeas() {
    currentSort = document.getElementById('sortBy').value;
    updateRankingTable();
}

function updateRankingTable() {
    const ideasWithScores = allIdeas.filter(idea => idea.latest_score);

    const sorted = [...ideasWithScores].sort((a, b) => {
        const aValue = currentSort === 'risk_adjusted_ev'
            ? a.latest_score[currentSort]
            : a.latest_score[currentSort];
        const bValue = currentSort === 'risk_adjusted_ev'
            ? b.latest_score[currentSort]
            : b.latest_score[currentSort];
        return bValue - aValue;
    });

    const tbody = document.getElementById('rankingTableBody');
    tbody.innerHTML = '';

    sorted.forEach((idea, index) => {
        const row = document.createElement('tr');
        const score = idea.latest_score;

        row.innerHTML = `
            <td><span class="rank-number">${index + 1}</span></td>
            <td><strong>${idea.name}</strong></td>
            <td><span class="category-badge">${getCategoryLabel(idea.category)}</span></td>
            <td class="score-cell ${getScoreClass(score.overall_score)}">${score.overall_score.toFixed(1)}</td>
            <td class="${getScoreClass(score.market_score)}">${score.market_score.toFixed(1)}</td>
            <td class="${getScoreClass(score.financial_score)}">${score.financial_score.toFixed(1)}</td>
            <td class="${getScoreClass(score.execution_score)}">${score.execution_score.toFixed(1)}</td>
            <td style="color: var(--success); font-weight: 600;">${formatCurrency(score.risk_adjusted_ev)}</td>
            <td>
                <button class="btn btn-danger" onclick="deleteIdea(${idea.id})" style="padding: 0.25rem 0.75rem; font-size: 0.8rem;">
                    🗑️
                </button>
            </td>
        `;

        tbody.appendChild(row);
    });
}

async function deleteIdea(ideaId) {
    if (!confirm('¿Estás seguro de eliminar esta idea?')) return;

    try {
        const response = await fetch(`${API_URL}/api/ideas/${ideaId}`, {
            method: 'DELETE'
        });

        if (response.ok) {
            await refreshData();
        } else {
            throw new Error('Failed to delete');
        }
    } catch (error) {
        console.error('Error deleting idea:', error);
        showError('No se pudo eliminar la idea');
    }
}

// ==========================================
// COMPARISON CHARTS
// ==========================================
function updateCompareCheckboxes() {
    const container = document.getElementById('compareCheckboxes');
    container.innerHTML = '';

    allIdeas.forEach(idea => {
        if (idea.latest_score) {
            const label = document.createElement('label');
            label.className = 'checkbox-label';
            label.innerHTML = `
                <input type="checkbox" value="${idea.id}" onchange="limitCheckboxes(this)">
                <span>${idea.name}</span>
            `;
            container.appendChild(label);
        }
    });
}

function limitCheckboxes(checkbox) {
    const checkboxes = document.querySelectorAll('#compareCheckboxes input[type="checkbox"]');
    const checked = Array.from(checkboxes).filter(cb => cb.checked);

    if (checked.length > 5) {
        checkbox.checked = false;
        alert('Máximo 5 ideas para comparar');
    }
}

function updateComparison() {
    const checkboxes = document.querySelectorAll('#compareCheckboxes input[type="checkbox"]:checked');
    const selectedIds = Array.from(checkboxes).map(cb => parseInt(cb.value));

    if (selectedIds.length === 0) {
        alert('Selecciona al menos una idea para comparar');
        return;
    }

    const selectedIdeas = allIdeas.filter(idea => selectedIds.includes(idea.id));

    createRadarChart(selectedIdeas);
    createBarChart(selectedIdeas);
}

function createRadarChart(ideas) {
    const ctx = document.getElementById('radarChart').getContext('2d');

    if (radarChart) radarChart.destroy();

    const datasets = ideas.map((idea, index) => ({
        label: idea.name,
        data: [
            idea.latest_score.market_score,
            idea.latest_score.financial_score,
            idea.latest_score.execution_score
        ],
        borderColor: getChartColor(index),
        backgroundColor: getChartColor(index, 0.2),
        borderWidth: 2
    }));

    radarChart = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: ['Mercado', 'Financiero', 'Ejecución'],
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            scales: {
                r: {
                    beginAtZero: true,
                    max: 100,
                    ticks: {
                        color: '#a0a6c5',
                        backdropColor: 'transparent'
                    },
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    },
                    pointLabels: {
                        color: '#ffffff',
                        font: {
                            size: 12,
                            weight: 'bold'
                        }
                    }
                }
            },
            plugins: {
                legend: {
                    labels: {
                        color: '#ffffff',
                        font: {
                            size: 11
                        }
                    }
                }
            }
        }
    });
}

function createBarChart(ideas) {
    const ctx = document.getElementById('barChart').getContext('2d');

    if (barChart) barChart.destroy();

    barChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ideas.map(idea => idea.name.substring(0, 20) + '...'),
            datasets: [{
                label: 'Risk-Adjusted EV',
                data: ideas.map(idea => idea.latest_score.risk_adjusted_ev),
                backgroundColor: ideas.map((_, idx) => getChartColor(idx, 0.8)),
                borderColor: ideas.map((_, idx) => getChartColor(idx)),
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        color: '#a0a6c5',
                        callback: function (value) {
                            return '$' + (value / 1000).toFixed(0) + 'k';
                        }
                    },
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    }
                },
                x: {
                    ticks: {
                        color: '#a0a6c5',
                        font: {
                            size: 10
                        }
                    },
                    grid: {
                        display: false
                    }
                }
            },
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: function (context) {
                            return formatCurrency(context.parsed.y);
                        }
                    }
                }
            }
        }
    });
}

// ==========================================
// FORM SUBMISSION
// ==========================================
async function submitIdea(event) {
    event.preventDefault();
    showLoading(true);

    const formData = {
        idea: {
            name: document.getElementById('ideaName').value,
            description: document.getElementById('ideaDescription').value || '',
            category: document.getElementById('ideaCategory').value,
            target_market: document.getElementById('ideaTarget').value || ''
        },
        market_data: {
            search_volume: parseInt(document.getElementById('searchVolume').value) || 0,
            trend_direction: document.getElementById('trendDirection').value,
            trend_growth_pct: parseFloat(document.getElementById('trendGrowth').value) || 0,
            competitor_count: parseInt(document.getElementById('competitorCount').value) || 0,
            avg_competitor_rating: parseFloat(document.getElementById('avgCompRating').value) || 0
        },
        financial: {
            estimated_price: parseFloat(document.getElementById('estimatedPrice').value) || 0,
            pricing_model: document.getElementById('pricingModel').value,
            estimated_cac: parseFloat(document.getElementById('estimatedCAC').value) || 0,
            estimated_ltv: parseFloat(document.getElementById('estimatedLTV').value) || 0,
            estimated_churn_pct: parseFloat(document.getElementById('churnPct').value) || 0,
            estimated_first_year_revenue: parseFloat(document.getElementById('firstYearRevenue').value) || 0
        },
        technical: {
            functional_scope: parseInt(document.getElementById('functionalScope').value) || 3,
            integrations_complexity: parseInt(document.getElementById('integrationsComplexity').value) || 3,
            persistence_complexity: parseInt(document.getElementById('persistenceComplexity').value) || 2,
            ui_complexity: parseInt(document.getElementById('uiComplexity').value) || 3,
            infrastructure_complexity: parseInt(document.getElementById('infraComplexity').value) || 2,
            estimated_weeks: parseFloat(document.getElementById('estimatedWeeks').value) || 16,
            has_required_skills: document.getElementById('hasRequiredSkills').checked
        }
    };

    try {
        // Create idea
        const createResponse = await fetch(`${API_URL}/api/ideas/full`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(formData)
        });

        if (!createResponse.ok) throw new Error('Failed to create idea');

        const newIdea = await createResponse.json();

        // Analyze idea
        const analyzeResponse = await fetch(`${API_URL}/api/analyze/${newIdea.id}`, {
            method: 'POST'
        });

        if (!analyzeResponse.ok) throw new Error('Failed to analyze idea');

        const analysis = await analyzeResponse.json();

        // Show result
        showAnalysisResult(newIdea.name, analysis);

        // Refresh data
        await refreshData();

        // Reset form
        document.getElementById('addIdeaForm').reset();

    } catch (error) {
        console.error('Error submitting idea:', error);
        showError('No se pudo crear la idea. Verifica los datos e intenta de nuevo.');
    } finally {
        showLoading(false);
    }
}

function showAnalysisResult(ideaName, analysis) {
    const container = document.getElementById('analysisResult');
    container.style.display = 'block';
    container.innerHTML = `
        <h3 style="color: var(--accent-cyan); margin-bottom: 1rem;">✅ Idea Analizada: ${ideaName}</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 1rem;">
            <div>
                <div style="font-size: 0.8rem; color: var(--text-muted);">Score General</div>
                <div style="font-size: 2rem; font-weight: 700; color: var(--accent-cyan);">${analysis.overall_score.toFixed(1)}/100</div>
            </div>
            <div>
                <div style="font-size: 0.8rem; color: var(--text-muted);">Mercado</div>
                <div style="font-size: 1.5rem; font-weight: 600;">${analysis.market_score.toFixed(1)}</div>
            </div>
            <div>
                <div style="font-size: 0.8rem; color: var(--text-muted);">Financiero</div>
                <div style="font-size: 1.5rem; font-weight: 600;">${analysis.financial_score.toFixed(1)}</div>
            </div>
            <div>
                <div style="font-size: 0.8rem; color: var(--text-muted);">Ejecución</div>
                <div style="font-size: 1.5rem; font-weight: 600;">${analysis.execution_score.toFixed(1)}</div>
            </div>
        </div>
        <div style="padding: 1rem; background: rgba(6, 214, 160, 0.1); border-left: 4px solid var(--success); border-radius: 8px;">
            <div style="font-size: 0.9rem; color: var(--text-secondary);">Expected Value Ajustado por Riesgo</div>
            <div style="font-size: 2rem; font-weight: 700; color: var(--success);">${formatCurrency(analysis.risk_adjusted_ev)}</div>
        </div>
    `;

    // Scroll to result
    container.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function resetForm() {
    document.getElementById('addIdeaForm').reset();
    document.getElementById('analysisResult').style.display = 'none';
}

// ==========================================
// EXPORT
// ==========================================
function exportResults() {
    const dataStr = JSON.stringify(allIdeas, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);

    const link = document.createElement('a');
    link.href = url;
    link.download = `oraculo_ideas_${new Date().toISOString().split('T')[0]}.json`;
    link.click();

    URL.revokeObjectURL(url);
}

// ==========================================
// IDEA INSIGHTS & RECOMMENDATIONS
// ==========================================
function generateIdeaInsights(idea, score) {
    const insights = {
        healthStatus: '',
        healthColor: '',
        healthIcon: '',
        conditions: [],
        recommendations: [],
        decision: '',
        nextStep: '',
        goNoGo: ''
    };

    // Determine overall health
    if (score.overall_score >= 75) {
        insights.healthStatus = 'Excelente';
        insights.healthColor = 'var(--success)';
        insights.healthIcon = '🟢';
        insights.goNoGo = 'GO';
    } else if (score.overall_score >= 60) {
        insights.healthStatus = 'Buena';
        insights.healthColor = 'var(--warning)';
        insights.healthIcon = '🟡';
        insights.goNoGo = 'GO (con mejoras)';
    } else if (score.overall_score >= 45) {
        insights.healthStatus = 'Regular';
        insights.healthColor = 'var(--warning)';
        insights.healthIcon = '🟠';
        insights.goNoGo = 'VALIDAR';
    } else {
        insights.healthStatus = 'Revisar';
        insights.healthColor = 'var(--danger)';
        insights.healthIcon = '🔴';
        insights.goNoGo = 'NO-GO';
    }

    // Market insights
    if (score.market_score < 60) {
        insights.conditions.push('❌ Mercado débil');
        insights.recommendations.push('Investigar nichos alternativos con menos competencia');
    } else if (score.market_score >= 75) {
        insights.conditions.push('✅ Mercado fuerte');
    }

    // Financial insights
    if (score.financial_score < 60) {
        insights.conditions.push('❌ Finanzas débiles');
        if (score.risk_adjusted_ev < 30000) {
            insights.recommendations.push('Aumentar precio o reducir CAC para mejorar márgenes');
        }
    } else if (score.financial_score >= 75) {
        insights.conditions.push('✅ Finanzas sólidas');
    }

    // Execution insights
    if (score.execution_score < 60) {
        insights.conditions.push('❌ Ejecución compleja');
        insights.recommendations.push('Simplificar MVP o adquirir skills faltantes');
    } else if (score.execution_score >= 75) {
        insights.conditions.push('✅ Ejecución viable');
    }

    // Risk factor
    if (score.risk_factor > 0.4) {
        insights.conditions.push('⚠️ Riesgo alto');
        insights.recommendations.push('Validar supuestos clave antes de invertir');
    } else if (score.risk_factor < 0.25) {
        insights.conditions.push('✅ Riesgo bajo');
    }

    // Generate decision criteria
    if (score.overall_score >= 75 && score.risk_adjusted_ev > 50000) {
        insights.decision = 'EJECUTAR YA - Alta probabilidad de éxito';
        insights.nextStep = '1. Validar con 5 clientes potenciales\n2. Crear landing page\n3. Empezar MVP';
    } else if (score.overall_score >= 60) {
        insights.decision = 'VALIDAR - Mejorar puntos débiles primero';
        insights.nextStep = '1. Mejorar: ' + (score.market_score < score.financial_score ?
            (score.market_score < score.execution_score ? 'Mercado' : 'Ejecución') :
            (score.financial_score < score.execution_score ? 'Finanzas' : 'Ejecución')) +
            '\n2. Re-analizar después de ajustes';
    } else if (score.overall_score >= 45) {
        insights.decision = 'PAUSAR - Requiere cambios significativos';
        insights.nextStep = '1. Rediseñar estrategia\n2. Buscar co-founder si falta expertise\n3. Explorar pivots';
    } else {
        insights.decision = 'DESCARTAR - Buscar mejor oportunidad';
        insights.nextStep = 'Enfocarse en ideas con score > 60';
    }

    // Add default recommendations if empty
    if (insights.recommendations.length === 0) {
        insights.recommendations.push('Mantener momentum y ejecutar rápido');
        insights.recommendations.push('Monitorear métricas clave semanalmente');
    }

    return insights;
}

// ==========================================
// UTILITIES
// ==========================================
function formatCurrency(value) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(value);
}

function getCategoryLabel(category) {
    const labels = {
        'saas': 'SaaS',
        'api': 'API/SDK',
        'tool': 'Dev Tool',
        'game': 'Videojuego',
        'comic': 'Comic',
        'manga': 'Manga',
        'design_asset': 'Design Asset',
        'course': 'Curso',
        'other': 'Otro'
    };
    return labels[category] || category;
}

function getScoreClass(score) {
    if (score >= 75) return 'score-high';
    if (score >= 50) return 'score-medium';
    return 'score-low';
}

function getChartColor(index, alpha = 1) {
    const colors = [
        `rgba(0, 240, 255, ${alpha})`,      // cyan
        `rgba(255, 0, 110, ${alpha})`,      // magenta
        `rgba(131, 56, 236, ${alpha})`,     // purple
        `rgba(255, 190, 11, ${alpha})`,     // gold
        `rgba(6, 214, 160, ${alpha})`       // green
    ];
    return colors[index % colors.length];
}

function showLoading(show) {
    document.getElementById('loadingOverlay').style.display = show ? 'flex' : 'none';
}

function showError(message) {
    alert('❌ ' + message);
}
