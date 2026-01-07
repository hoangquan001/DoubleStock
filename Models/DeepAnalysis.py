from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import date

class MarketRegime(BaseModel):
    """Phân loại trạng thái thị trường"""
    date: date
    
    # Regime classification
    market_regime: str                  # "Bull Market", "Bear Market", "Sideways", "High Volatility", "Low Volatility"
    regime_strength: float              # 0-100
    regime_duration_days: int           # Số ngày trong regime hiện tại
    
    # Volatility state
    volatility_regime: str              # "Low", "Normal", "High", "Extreme"
    vix_equivalent: Optional[float] = None
    
    # Trend state
    trend_state: str                    # "Strong Uptrend", "Uptrend", "Neutral", "Downtrend", "Strong Downtrend"
    trend_strength_score: float         # 0-100
    
    # Market breadth
    advancing_stocks: int               # Số mã tăng
    declining_stocks: int               # Số mã giảm
    advance_decline_ratio: float
    market_breadth_score: float         # 0-100
    
    # Sector rotation
    leading_sectors: List[str]          # Top 3 sectors
    lagging_sectors: List[str]          # Bottom 3 sectors
    rotation_signal: str                # "Risk On", "Risk Off", "Neutral"
    
    # Liquidity
    market_liquidity: str               # "Abundant", "Normal", "Tight", "Scarce"
    margin_debt_trend: Optional[str] = None     # "Increasing", "Decreasing", "Stable"
    
    # Sentiment extremes
    is_extreme_greed: bool
    is_extreme_fear: bool
    contrarian_opportunity: Optional[str] = None
    
    # Recommended strategy
    optimal_strategy: str               # "Aggressive Growth", "Growth", "Balanced", "Defensive", "Cash"
    recommended_exposure: float         # % exposure đề xuất (0-100)


class IntermarketAnalysis(BaseModel):
    """Phân tích liên thị trường"""
    analysis_date: date
    
    # Stock vs Bonds
    stock_bond_ratio: float                         # VN-Index / Bond yield
    risk_appetite: str                              # "High", "Medium", "Low"
    
    # Stock vs Commodities
    stock_commodity_correlation: float
    inflation_hedge_demand: str                     # "High", "Medium", "Low"
    
    # Stock vs USD
    vnd_usd_trend: str                              # "Strengthening", "Weakening", "Stable"
    currency_impact_on_stocks: str                  # "Positive", "Negative", "Neutral"
    
    # Regional comparison
    vietnam_vs_asia_performance: float              # % relative performance
    vietnam_vs_emerging_markets: float
    
    # Flow analysis
    foreign_capital_flow: str                       # "Inflow", "Outflow", "Neutral"
    regional_flow_direction: str                    # "Into Vietnam", "Out of Vietnam"
    
    # Divergences
    divergences_detected: List[str]                 # Các divergence quan trọng
    
    # Signals
    intermarket_signal: str                         # "Risk On", "Risk Off", "Transitioning"
    asset_allocation_recommendation: Dict[str, float]   # {"Stocks": 60, "Bonds": 30, "Cash": 10}


class SeasonalityPattern(BaseModel):
    """Mẫu hình theo mùa"""
    symbol: str
    
    # Monthly patterns
    best_months: List[str]              # Tháng tốt nhất lịch sử
    worst_months: List[str]             # Tháng tệ nhất
    current_month_performance: str      # "Above Average", "Average", "Below Average"
    
    # Quarterly patterns
    best_quarter: str                   # Q1, Q2, Q3, Q4
    current_quarter_tendency: str       # "Bullish", "Neutral", "Bearish"
    
    # Day of week
    best_day_of_week: Optional[str] = None
    worst_day_of_week: Optional[str] = None
    
    # Special periods
    pre_tet_performance: Optional[str] = None       # Hiệu suất trước Tết
    post_tet_performance: Optional[str] = None
    year_end_rally: Optional[bool] = None
    
    # Holiday effects
    holiday_effect: Optional[str] = None            # "Positive", "Negative", "None"
    
    # Current seasonality
    current_seasonal_bias: str          # "Bullish", "Bearish", "Neutral"
    seasonal_strength: float            # 0-100
    
    # Recommendation
    seasonal_strategy: str              # "Favor Long", "Favor Short", "Stay Neutral"


class LiquidityProfile(BaseModel):
    """Hồ sơ thanh khoản chi tiết"""
    symbol: str
    analysis_date: date
    
    # Volume analysis
    average_daily_volume_20d: int
    average_daily_volume_50d: int
    current_volume_vs_avg: float                    # % so với trung bình
    
    volume_trend: str                               # "Increasing", "Decreasing", "Stable"
    volume_consistency_score: float                 # 0-100
    
    # Value analysis
    average_daily_value_20d: float                  # Tỷ VND
    dollar_volume_rank: Optional[int] = None        # Xếp hạng theo giá trị GD
    
    # Liquidity ratios
    turnover_ratio: float                           # Volume / Outstanding shares
    velocity: float                                 # Vòng quay vốn
    
    # Market depth
    bid_ask_spread_avg: float                       # Spread trung bình
    order_book_depth_score: float                   # 0-100
    
    # Impact cost
    estimated_impact_cost_1m_vnd: float             # Chi phí tác động khi giao dịch 1 tỷ
    estimated_impact_cost_5m_vnd: float
    price_impact_score: float                       # 0-100 (càng thấp càng tốt)
    
    # Liquidity classification
    liquidity_tier: str                             # "Very High", "High", "Medium", "Low", "Very Low"
    institutional_tradability: str                  # "Easy", "Moderate", "Difficult"
    
    # Time to liquidate
    days_to_liquidate_10m_usd: Optional[float] = None
    
    # Risk
    liquidity_risk: str                             # "Low", "Medium", "High"


class ValueChainPosition(BaseModel):
    """Vị trí trong chuỗi giá trị"""
    symbol: str
    industry: str
    analysis_date: date
    
    # Value chain position
    position: str                       # "Upstream", "Midstream", "Downstream", "Integrated"
    position_description: str
    
    # Margins comparison
    gross_margin: float
    industry_average_gross_margin: float
    margin_advantage: str               # "High", "Average", "Low"
    
    # Pricing power
    pricing_power: str                  # "Strong", "Moderate", "Weak"
    ability_to_pass_costs: str          # "High", "Medium", "Low"
    
    # Bargaining position
    supplier_power: str                 # "High", "Medium", "Low"
    customer_power: str
    
    # Value capture
    value_capture_score: float          # 0-100 (khả năng thu giá trị)
    
    # Vulnerabilities
    cost_pressure_exposure: str         # "High", "Medium", "Low"
    commoditization_risk: str
    
    # Strategic position
    strategic_importance: str           # "Critical", "Important", "Moderate"
    competitive_moat: str               # "Wide", "Narrow", "None"
    
    # Future outlook
    position_sustainability: str        # "Strong", "Moderate", "Weak"
    disruption_risk: str                # "High", "Medium", "Low"


class EarningsQuality(BaseModel):
    """Chất lượng lợi nhuận"""
    symbol: str
    period: str
    year: int
    report_date: date
    
    # Cash vs Accrual
    net_income: float
    operating_cash_flow: float
    accruals: float                                 # Net Income - OCF
    accruals_ratio: float                           # Accruals / Total Assets
    
    # Quality scores
    earnings_quality_score: float                   # 0-100 (càng cao càng tốt)
    cash_flow_quality: str                          # "High", "Medium", "Low"
    
    # Red flags
    revenue_recognition_issues: Optional[bool] = None
    inventory_buildup: Optional[bool] = None
    receivables_growth_vs_revenue: Optional[float] = None
    
    # Sustainability
    earnings_sustainability: str                    # "High", "Medium", "Low"
    one_time_items_impact: Optional[float] = None   # % of net income
    
    # Manipulation indicators
    beneish_m_score: Optional[float] = None         # M-Score (> 2.22 nghi ngờ)
    altman_z_score: Optional[float] = None          # Z-Score (distress indicator)
    
    # Quality indicators
    consistent_earnings: bool                       # Earnings có ổn định không?
    earnings_smoothing_detected: Optional[bool] = None
    
    # Recommendation
    quality_rating: str                             # "Excellent", "Good", "Fair", "Poor", "Very Poor"
    trustworthiness: str                            # "High", "Medium", "Low"
    adjustment_recommendation: Optional[str] = None


class CyclePosition(BaseModel):
    """Vị trí trong chu kỳ kinh tế/ngành"""
    symbol: str
    analysis_date: date
    
    # Economic cycle
    economic_cycle_stage: str           # "Early Expansion", "Mid Expansion", "Late Expansion", "Early Contraction", "Mid Contraction", "Late Contraction"
    company_sensitivity_to_cycle: str   # "High", "Medium", "Low"
    
    # Industry cycle
    industry_cycle_stage: str
    industry_cycle_length: Optional[int] = None     # Độ dài chu kỳ (tháng)
    current_position_in_cycle: str      # "Peak", "Growth", "Mature", "Decline"
    
    # Product lifecycle
    main_product_lifecycle_stage: str   # "Introduction", "Growth", "Maturity", "Decline"
    
    # Business cycle
    revenue_cycle_position: str         # "Trough", "Recovery", "Expansion", "Peak", "Contraction"
    margin_cycle_position: str
    
    # Timing
    months_into_current_stage: int
    expected_months_remaining: Optional[int] = None
    
    # Historical patterns
    typical_cycle_duration: Optional[int] = None
    cycle_consistency_score: float      # 0-100
    
    # Investment implications
    cycle_investment_rating: str        # "Excellent", "Good", "Fair", "Poor"
    optimal_entry_timing: str           # "Now", "Wait", "Early"
    optimal_exit_timing: str            # "Hold", "Reduce", "Exit Soon"
    
    # Risk
    cycle_risk: str                     # "Low", "Medium", "High"
    downturn_proximity: str             # "Far", "Moderate", "Near"


class CompetitiveAdvantageScore(BaseModel):
    """Điểm lợi thế cạnh tranh (Economic Moat)"""
    symbol: str
    analysis_date: date
    
    # Moat sources
    brand_strength_score: float         # 0-100
    cost_advantage_score: float
    network_effect_score: float
    switching_cost_score: float
    regulatory_advantage_score: float
    
    # Overall moat
    moat_rating: str                    # "Wide", "Narrow", "None"
    moat_score: float                   # 0-100
    moat_sustainability: str            # "Sustainable", "Eroding", "Building"
    
    # Barriers to entry
    entry_barriers: str                 # "Very High", "High", "Medium", "Low"
    threat_of_new_entrants: str         # "Very Low", "Low", "Medium", "High"
    
    # Competitive position
    market_position: str                # "Dominant", "Leader", "Challenger", "Follower", "Niche"
    market_share_trend: str             # "Gaining", "Stable", "Losing"
    
    # Pricing power
    pricing_power_score: float          # 0-100
    
    # Innovation
    innovation_capability: str          # "Leading", "Competitive", "Lagging"
    r_and_d_effectiveness: Optional[str] = None
    
    # Customer loyalty
    customer_retention_rate: Optional[float] = None
    customer_lifetime_value: Optional[str] = None   # "High", "Medium", "Low"
    
    # Competitive dynamics
    competitive_intensity: str          # "Very High", "High", "Moderate", "Low"
    industry_profitability: str         # "Very High", "High", "Average", "Low"
    
    # Future outlook
    moat_trend: str                     # "Strengthening", "Stable", "Weakening"
    long_term_competitiveness: str      # "Strong", "Moderate", "Weak"
    
    # Investment implications
    quality_rating: str                 # "Excellent", "Good", "Fair", "Poor"
    suitable_for_longterm: bool
