"""
Model Relationships & Cross-References
Định nghĩa các mối quan hệ và tương tác giữa các models
"""

from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import date

class StockRelationship(BaseModel):
    """Mối quan hệ giữa các cổ phiếu"""
    base_symbol: str
    related_symbol: str
    relationship_type: str              # "Parent-Subsidiary", "Supplier", "Customer", "Competitor", "Partner"
    relationship_strength: str          # "Strong", "Moderate", "Weak"
    
    # Impact analysis
    price_correlation: Optional[float] = None
    news_correlation: Optional[float] = None
    impact_direction: str               # "Positive", "Negative", "Mixed"
    impact_magnitude: str               # "High", "Medium", "Low"
    
    # Details
    description: Optional[str] = None
    revenue_dependency: Optional[float] = None      # % revenue phụ thuộc


class CrossAssetInfluence(BaseModel):
    """Ảnh hưởng xuyên tài sản (stocks, bonds, commodities, forex)"""
    stock_symbol: str
    analysis_date: date
    
    # Commodity influences
    oil_sensitivity: Optional[float] = None         # -1 to 1
    gold_sensitivity: Optional[float] = None
    copper_sensitivity: Optional[float] = None
    
    # Forex influences
    usd_vnd_sensitivity: Optional[float] = None
    
    # Interest rate sensitivity
    interest_rate_sensitivity: float                # -1 to 1
    duration_equivalent: Optional[float] = None     # Giống bond duration
    
    # Index influences
    vn_index_beta: float
    sector_index_beta: float
    global_market_beta: Optional[float] = None
    
    # Key drivers
    primary_driver: str                             # "Interest Rates", "Oil", "USD", "VN-Index"
    secondary_drivers: List[str]


class EventImpactChain(BaseModel):
    """Chuỗi tác động của sự kiện"""
    event_id: str
    event_type: str                     # "Macro", "Political", "Company", "Sector"
    event_date: date
    event_description: str
    
    # Direct impacts
    directly_affected_stocks: List[str]
    direct_impact_score: Dict[str, float]           # {symbol: impact_score}
    
    # Secondary impacts (ripple effects)
    secondary_affected_stocks: Optional[List[str]] = None
    secondary_impact_score: Optional[Dict[str, float]] = None
    
    # Sector impacts
    affected_sectors: List[str]
    sector_impact_score: Dict[str, float]
    
    # Timeline
    immediate_impact: str               # "Positive", "Negative", "Neutral"
    short_term_impact: Optional[str] = None         # 1-3 months
    long_term_impact: Optional[str] = None          # > 6 months
    
    # Impact chain visualization
    impact_propagation_path: List[str]              # Đường truyền tác động


class ThematicExposure(BaseModel):
    """Exposure theo chủ đề đầu tư"""
    symbol: str
    analysis_date: date
    
    # Mega trends
    digital_transformation_exposure: float          # 0-100
    green_energy_exposure: float
    ai_ml_exposure: float
    ecommerce_exposure: float
    fintech_exposure: float
    
    # Vietnam-specific themes
    urbanization_exposure: float
    middle_class_growth_exposure: float
    export_oriented_exposure: float
    domestic_consumption_exposure: float
    
    # ESG themes
    esg_leader: bool
    climate_aligned: Optional[bool] = None
    
    # Investment themes
    primary_theme: str                  # "Growth", "Value", "Dividend", "Cyclical", "Defensive"
    theme_consistency: float            # 0-100
    
    # Recommendations
    suitable_for_strategies: List[str]  # "ESG", "Growth", "Income", "Thematic", "Core"


class FactorExposure(BaseModel):
    """Exposure theo các yếu tố đầu tư (Factor Investing)"""
    symbol: str
    analysis_date: date
    
    # Classic factors
    value_score: float                  # 0-100
    growth_score: float
    momentum_score: float
    quality_score: float
    size_score: float                   # Large cap vs Small cap
    volatility_score: float
    
    # Additional factors
    liquidity_score: float
    profitability_score: float
    leverage_score: float
    
    # Factor tilt
    dominant_factor: str                # "Value", "Growth", "Momentum", "Quality"
    factor_purity: float                # 0-100 (độ thuần của factor)
    
    # Multi-factor score
    composite_factor_score: float       # Tổng hợp các factors
    factor_diversification: float       # Đa dạng hóa factor
    
    # Recommendations
    factor_investment_rating: str       # "Strong", "Moderate", "Weak"
    complementary_factors: List[str]    # Factors bổ sung nên có


class RiskFactorMatrix(BaseModel):
    """Ma trận rủi ro đa chiều"""
    symbol: str
    assessment_date: date
    
    # Systematic risks
    market_risk: float                  # 0-100
    sector_risk: float
    country_risk: float
    
    # Company-specific risks
    financial_risk: float
    operational_risk: float
    strategic_risk: float
    
    # External risks
    regulatory_risk: float
    political_risk: float
    economic_risk: float
    environmental_risk: float
    
    # Risk interactions
    risk_correlations: Dict[str, float]             # Correlation giữa các risks
    compound_risk_score: float                      # Rủi ro tổng hợp
    
    # Risk concentration
    risk_diversification_score: float               # 0-100
    concentration_risk: str             # "High", "Medium", "Low"
    
    # Risk-adjusted metrics
    sharpe_ratio: Optional[float] = None
    sortino_ratio: Optional[float] = None
    max_drawdown_risk: Optional[float] = None
    
    # Recommendations
    overall_risk_rating: str            # "Very High", "High", "Medium", "Low", "Very Low"
    risk_mitigation_suggestions: List[str]


class PortfolioFit(BaseModel):
    """Phù hợp với danh mục đầu tư"""
    symbol: str
    analysis_date: date
    
    # Portfolio role
    recommended_role: str               # "Core", "Satellite", "Tactical", "Opportunistic"
    position_sizing_suggestion: str     # "Large (>10%)", "Medium (5-10%)", "Small (<5%)"
    
    # Diversification benefit
    diversification_score: float        # 0-100
    correlation_with_major_holdings: str    # "Low", "Medium", "High"
    unique_exposure: List[str]          # Exposure độc đáo
    
    # Risk contribution
    portfolio_risk_contribution: str    # "High", "Medium", "Low"
    volatility_impact: str              # "Increases", "Decreases", "Neutral"
    
    # Return enhancement
    return_enhancement_potential: str   # "High", "Medium", "Low"
    alpha_potential: Optional[float] = None
    
    # Balance considerations
    complements_existing_holdings: bool
    creates_concentration: bool
    fills_gap: Optional[str] = None     # Gap nào được lấp đầy
    
    # Suitability
    suitable_for_portfolio_types: List[str]     # "Conservative", "Balanced", "Aggressive", "Income"
    not_suitable_for: Optional[List[str]] = None
    
    # Timing
    entry_timing: str                   # "Good", "Fair", "Poor"
    optimal_holding_period: str         # "Short-term", "Medium-term", "Long-term"


class SectorInterrelation(BaseModel):
    """Mối quan hệ giữa các ngành"""
    sector_1: str
    sector_2: str
    analysis_date: date
    
    # Correlation
    price_correlation: float            # -1 to 1
    correlation_stability: str          # "Stable", "Variable", "Unstable"
    
    # Lead-lag relationship
    relationship_type: str              # "Leading", "Lagging", "Coincident", "Independent"
    lead_lag_days: Optional[int] = None
    
    # Economic linkage
    economic_linkage: str               # "Strong", "Moderate", "Weak", "None"
    linkage_type: str                   # "Supplier-Customer", "Complementary", "Substitute", "Independent"
    
    # Performance divergence
    performance_divergence: float       # % divergence
    is_diverging: bool
    
    # Rotation pattern
    rotation_signal: Optional[str] = None       # "Rotate from Sector1 to Sector2", "Rotate from Sector2 to Sector1", "No rotation"


class GlobalMarketLinkage(BaseModel):
    """Liên kết với thị trường toàn cầu"""
    vietnam_market_date: date
    
    # US Market influence
    sp500_correlation: float
    nasdaq_correlation: float
    dow_jones_correlation: float
    us_market_lead_lag: int             # Days (+ means Vietnam lags)
    
    # Asian markets
    china_correlation: float
    hong_kong_correlation: float
    singapore_correlation: float
    
    # Emerging markets
    em_index_correlation: float
    
    # Global factors
    global_risk_appetite_influence: str     # "High", "Medium", "Low"
    contagion_risk: str                     # "High", "Medium", "Low"
    
    # Decoupling analysis
    is_decoupling: bool
    decoupling_strength: Optional[float] = None
    
    # Investment implications
    global_diversification_benefit: str     # "High", "Medium", "Low"
    safe_haven_characteristics: Optional[str] = None


class DataDependency(BaseModel):
    """Phụ thuộc dữ liệu giữa các models"""
    model_name: str
    
    # Required data sources
    required_models: List[str]          # Models cần thiết
    optional_models: List[str]          # Models optional
    
    # Data freshness requirements
    data_freshness_requirement: str     # "Real-time", "Daily", "Weekly", "Monthly"
    
    # Calculation dependencies
    depends_on_calculations: List[str]  # Tính toán phụ thuộc
    
    # Update frequency
    recommended_update_frequency: str
    
    # Data quality impact
    data_quality_sensitivity: str       # "High", "Medium", "Low"
