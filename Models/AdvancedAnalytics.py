from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import date, datetime

class AnomalyDetection(BaseModel):
    """Phát hiện bất thường trong giao dịch"""
    symbol: str
    detection_date: datetime
    
    # Loại bất thường
    anomaly_type: str                   # "Price", "Volume", "Spread", "Pattern", "News"
    severity: str                       # "Critical", "High", "Medium", "Low"
    
    # Chi tiết
    description: str
    detected_value: float               # Giá trị phát hiện
    expected_value: float               # Giá trị kỳ vọng
    deviation_percent: float            # % chênh lệch
    
    # Thống kê
    z_score: Optional[float] = None     # Z-score so với lịch sử
    probability: float                  # Xác suất bất thường (0-1)
    
    # Context
    market_condition: Optional[str] = None      # Điều kiện thị trường
    related_events: Optional[List[str]] = None  # Sự kiện liên quan
    
    # Classification
    is_suspicious: bool                 # Có đáng ngờ không?
    potential_manipulation: bool        # Có khả năng thao túng?
    
    # Actions
    recommended_action: str             # "Monitor", "Investigate", "Alert", "No action"
    alert_sent: bool = False


class MarketManipulationSignal(BaseModel):
    """Tín hiệu thao túng thị trường"""
    symbol: str
    detection_date: datetime
    
    # Loại thao túng nghi ngờ
    manipulation_type: str              # "Pump and Dump", "Spoofing", "Layering", "Wash Trading", "Painting the Tape"
    confidence_score: float             # 0-1 (độ tin cậy)
    
    # Bằng chứng
    evidence: List[str]                 # Các bằng chứng
    suspicious_patterns: List[str]      # Pattern đáng ngờ
    
    # Volume analysis
    unusual_volume_spike: bool
    volume_vs_average: float            # So với trung bình
    
    # Price action
    unusual_price_movement: bool
    price_volatility: float
    correlation_with_volume: float
    
    # Order book
    spoofing_detected: bool             # Có đặt lệnh giả không?
    layering_detected: bool             # Có layering không?
    order_cancellation_rate: Optional[float] = None
    
    # Time patterns
    suspicious_timing: bool             # Timing đáng ngờ?
    before_news_release: Optional[bool] = None
    end_of_day_manipulation: Optional[bool] = None
    
    # Network analysis
    coordinated_trading: Optional[bool] = None      # Giao dịch phối hợp?
    related_accounts: Optional[List[str]] = None    # Tài khoản liên quan
    
    # Risk assessment
    risk_level: str                     # "Extreme", "High", "Medium", "Low"
    should_report: bool                 # Nên báo cáo không?
    

class PriceTargetTracking(BaseModel):
    """Theo dõi mục tiêu giá từ nhiều nguồn"""
    symbol: str
    tracking_date: date
    
    # Analyst targets
    analyst_average_target: Optional[float] = None
    analyst_high_target: Optional[float] = None
    analyst_low_target: Optional[float] = None
    analyst_median_target: Optional[float] = None
    number_of_analysts: Optional[int] = None
    
    # AI model targets
    ai_model_target: Optional[float] = None
    ai_confidence: Optional[float] = None
    
    # Technical targets
    technical_resistance_levels: Optional[List[float]] = None
    technical_support_levels: Optional[List[float]] = None
    
    # Fair value estimates
    dcf_fair_value: Optional[float] = None          # Discounted Cash Flow
    pe_fair_value: Optional[float] = None           # Based on P/E
    pb_fair_value: Optional[float] = None           # Based on P/B
    
    # Current vs targets
    current_price: float
    upside_to_analyst_target: Optional[float] = None    # % upside
    upside_to_ai_target: Optional[float] = None
    upside_to_fair_value: Optional[float] = None
    
    # Consensus
    overall_target_price: float                     # Mục tiêu tổng hợp
    probability_of_reaching: float                  # Xác suất đạt được (%)
    expected_timeframe: Optional[str] = None        # "1-3 months", "3-6 months", "6-12 months"


class CatalystCalendar(BaseModel):
    """Lịch sự kiện quan trọng (Catalyst)"""
    symbol: str
    catalyst_date: date
    
    # Loại catalyst
    catalyst_type: str                  # "Earnings", "Dividend", "Product Launch", "M&A", "Regulatory Approval", "Conference"
    title: str
    description: Optional[str] = None
    
    # Importance
    importance: str                     # "Critical", "High", "Medium", "Low"
    expected_impact: str                # "Very Positive", "Positive", "Neutral", "Negative", "Very Negative"
    
    # Estimates (nếu là earnings)
    estimated_eps: Optional[float] = None
    estimated_revenue: Optional[float] = None
    analyst_estimates_beat_rate: Optional[float] = None     # % lần beat estimate
    
    # Market expectations
    market_priced_in: Optional[str] = None          # "Fully", "Partially", "Not priced in"
    surprise_potential: Optional[str] = None        # "High", "Medium", "Low"
    
    # Historical impact
    historical_average_move: Optional[float] = None # % di chuyển giá trung bình sau sự kiện
    historical_volatility_increase: Optional[float] = None
    
    # Trading strategy
    pre_catalyst_strategy: Optional[str] = None     # "Buy", "Sell", "Hold", "Wait"
    post_catalyst_strategy: Optional[str] = None
    
    # Countdown
    days_until_catalyst: int
    is_imminent: bool                               # < 7 days


class CorrelationMatrix(BaseModel):
    """Ma trận tương quan giữa các cổ phiếu/yếu tố"""
    base_symbol: str                    # Cổ phiếu gốc
    analysis_date: date
    period: str                         # "1M", "3M", "6M", "1Y"
    
    # Correlation với các stocks khác
    stock_correlations: Dict[str, float]            # {symbol: correlation_coefficient}
    highly_correlated_stocks: List[str]             # Stocks có correlation > 0.7
    
    # Correlation với chỉ số
    vn_index_correlation: Optional[float] = None
    sector_index_correlation: Optional[float] = None
    us_market_correlation: Optional[float] = None   # S&P500, Dow Jones
    
    # Correlation với commodities
    oil_correlation: Optional[float] = None
    gold_correlation: Optional[float] = None
    usd_correlation: Optional[float] = None
    
    # Correlation với macro factors
    gdp_correlation: Optional[float] = None
    interest_rate_correlation: Optional[float] = None
    inflation_correlation: Optional[float] = None
    
    # Beta
    market_beta: Optional[float] = None             # Beta so với VN-Index
    sector_beta: Optional[float] = None             # Beta so với sector
    
    # Interpretation
    correlation_strength: str                       # "Very Strong", "Strong", "Moderate", "Weak"
    diversification_benefit: str                    # "High", "Medium", "Low"
    systematic_risk: str                            # "High", "Medium", "Low"


class EarningsSurprise(BaseModel):
    """Bất ngờ trong kết quả kinh doanh"""
    symbol: str
    earnings_date: date
    period: str                         # "Q1", "Q2", "Q3", "Q4"
    year: int
    
    # Actual vs Estimate
    actual_eps: float
    estimated_eps: float
    eps_surprise: float                 # Actual - Estimated
    eps_surprise_percent: float         # % surprise
    
    actual_revenue: Optional[float] = None
    estimated_revenue: Optional[float] = None
    revenue_surprise: Optional[float] = None
    revenue_surprise_percent: Optional[float] = None
    
    # Classification
    surprise_type: str                  # "Positive", "Negative", "In-line"
    surprise_magnitude: str             # "Large", "Moderate", "Small"
    
    # Market reaction
    price_change_on_announcement: Optional[float] = None    # % change
    volume_spike: Optional[float] = None                    # % increase in volume
    
    # Guidance
    guidance_provided: Optional[bool] = None
    guidance_direction: Optional[str] = None        # "Raised", "Lowered", "Maintained"
    
    # Historical context
    consecutive_beats: Optional[int] = None         # Số lần beat liên tiếp
    beat_rate_history: Optional[float] = None       # % lần beat trong lịch sử
    
    # Impact
    analyst_rating_changes: Optional[int] = None    # Số analyst thay đổi rating
    price_target_changes: Optional[float] = None    # Thay đổi target price trung bình


class RelativeStrengthAnalysis(BaseModel):
    """Phân tích sức mạnh tương đối"""
    symbol: str
    analysis_date: date
    
    # RS vs Market
    rs_vs_vnindex_1m: float             # Relative Strength 1 tháng
    rs_vs_vnindex_3m: float
    rs_vs_vnindex_6m: float
    rs_vs_vnindex_1y: float
    
    # RS vs Sector
    rs_vs_sector_1m: float
    rs_vs_sector_3m: float
    rs_vs_sector_6m: float
    rs_vs_sector_1y: float
    
    # RS Rating (0-100)
    rs_rating: float                    # Xếp hạng RS so với toàn thị trường
    sector_rs_rating: float             # Xếp hạng RS trong ngành
    
    # Trend
    rs_trend: str                       # "Strengthening", "Weakening", "Stable"
    is_outperforming: bool              # Có outperform không?
    
    # Rankings
    market_rank: Optional[int] = None   # Xếp hạng trong toàn thị trường
    sector_rank: Optional[int] = None   # Xếp hạng trong ngành
    
    # Momentum
    price_momentum_score: float         # 0-100
    momentum_quality: str               # "Strong", "Moderate", "Weak"
    
    # Investment implication
    relative_strength_signal: str       # "Strong Buy", "Buy", "Hold", "Sell", "Strong Sell"
    leadership_status: str              # "Leader", "Improving", "Laggard"


class SmartMoneyIndicator(BaseModel):
    """Chỉ báo Smart Money - Theo dõi tiền thông minh"""
    symbol: str
    date: date
    
    # Institutional activity
    institutional_buying: float         # Mua ròng của tổ chức (tỷ VND)
    institutional_ownership_trend: str  # "Increasing", "Decreasing", "Stable"
    
    # Insider activity
    insider_buying_count: int           # Số giao dịch mua của insider
    insider_selling_count: int          # Số giao dịch bán
    insider_net_buying: float           # Mua ròng của insider (tỷ VND)
    insider_sentiment: str              # "Bullish", "Bearish", "Neutral"
    
    # Dark pool activity (nếu có data)
    dark_pool_volume: Optional[int] = None
    dark_pool_percent: Optional[float] = None       # % của total volume
    
    # Options flow (nếu có options)
    unusual_options_activity: Optional[bool] = None
    call_put_ratio: Optional[float] = None
    
    # Smart money score
    smart_money_score: float            # 0-100 (càng cao càng nhiều smart money)
    smart_money_signal: str             # "Strong Accumulation", "Accumulation", "Neutral", "Distribution", "Strong Distribution"
    
    # Divergence
    price_vs_smart_money: str           # "Aligned", "Diverging"
    divergence_type: Optional[str] = None   # "Bullish Divergence", "Bearish Divergence", None
    
    # Confidence
    signal_strength: str                # "Very Strong", "Strong", "Moderate", "Weak"
    reliability_score: float            # 0-1
