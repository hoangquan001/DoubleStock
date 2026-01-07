from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import date, datetime

class AIPrediction(BaseModel):
    """Dự đoán từ AI - Kết quả phân tích và dự báo"""
    symbol: str
    prediction_date: datetime
    model_version: str                  # Phiên bản model AI
    
    # Dự đoán giá
    predicted_price_1d: Optional[float] = None      # Giá dự đoán 1 ngày
    predicted_price_7d: Optional[float] = None      # Giá dự đoán 7 ngày
    predicted_price_30d: Optional[float] = None     # Giá dự đoán 30 ngày
    predicted_price_90d: Optional[float] = None     # Giá dự đoán 90 ngày
    
    # Xu hướng
    trend_prediction: str               # "Strong Uptrend", "Uptrend", "Sideways", "Downtrend", "Strong Downtrend"
    trend_confidence: float             # 0-1 (độ tin cậy)
    
    # Khuyến nghị
    recommendation: str                 # "Strong Buy", "Buy", "Hold", "Sell", "Strong Sell"
    recommendation_score: float         # -1 to 1
    confidence_level: float             # 0-1
    
    # Điểm số đánh giá
    technical_score: Optional[float] = None         # Điểm kỹ thuật (0-100)
    fundamental_score: Optional[float] = None       # Điểm cơ bản (0-100)
    sentiment_score: Optional[float] = None         # Điểm tâm lý (0-100)
    overall_score: Optional[float] = None           # Điểm tổng hợp (0-100)
    
    # Xác suất
    probability_up: Optional[float] = None          # Xác suất tăng (%)
    probability_down: Optional[float] = None        # Xác suất giảm (%)
    probability_sideways: Optional[float] = None    # Xác suất đi ngang (%)
    
    # Mức hỗ trợ & kháng cự
    support_levels: Optional[List[float]] = None    # Các mức hỗ trợ
    resistance_levels: Optional[List[float]] = None # Các mức kháng cự
    
    # Stop loss & Take profit đề xuất
    suggested_entry_price: Optional[float] = None   # Giá vào lệnh đề xuất
    suggested_stop_loss: Optional[float] = None     # Stop loss
    suggested_take_profit: Optional[List[float]] = None # Take profit levels
    
    # Rủi ro
    risk_level: Optional[str] = None                # "Very High", "High", "Medium", "Low", "Very Low"
    volatility_forecast: Optional[str] = None       # "High", "Medium", "Low"
    
    # Yếu tố ảnh hưởng
    key_factors: Optional[List[str]] = None         # Yếu tố chính ảnh hưởng
    positive_signals: Optional[List[str]] = None    # Tín hiệu tích cực
    negative_signals: Optional[List[str]] = None    # Tín hiệu tiêu cực
    
    # Feature importance (AI explainability)
    feature_importance: Optional[Dict[str, float]] = None  # Mức độ quan trọng của từng đặc trưng


class StockScore(BaseModel):
    """Điểm tổng hợp cổ phiếu - Đánh giá toàn diện"""
    symbol: str
    score_date: date
    
    # Điểm tổng hợp
    total_score: float                  # 0-100 (Điểm tổng)
    rating: str                         # "Excellent", "Very Good", "Good", "Fair", "Poor"
    
    # Điểm chi tiết theo từng khía cạnh
    
    # 1. Tài chính (Financial Strength)
    financial_score: float              # 0-100
    profitability_score: Optional[float] = None     # Khả năng sinh lời
    growth_score: Optional[float] = None            # Tăng trưởng
    liquidity_score: Optional[float] = None         # Thanh khoản
    debt_score: Optional[float] = None              # Quản lý nợ
    
    # 2. Định giá (Valuation)
    valuation_score: float              # 0-100
    pe_valuation: Optional[str] = None              # "Undervalued", "Fair", "Overvalued"
    pb_valuation: Optional[str] = None
    relative_valuation: Optional[str] = None        # So với ngành
    
    # 3. Kỹ thuật (Technical)
    technical_score: float              # 0-100
    trend_strength: Optional[float] = None          # Độ mạnh xu hướng
    momentum_score: Optional[float] = None          # Động lượng
    volume_score: Optional[float] = None            # Khối lượng
    
    # 4. Tâm lý thị trường (Sentiment)
    sentiment_score: float              # 0-100
    news_sentiment: Optional[float] = None
    analyst_sentiment: Optional[float] = None
    social_sentiment: Optional[float] = None
    
    # 5. Vĩ mô (Macro Environment)
    macro_score: Optional[float] = None             # 0-100
    sector_performance: Optional[float] = None      # Hiệu suất ngành
    economic_conditions: Optional[float] = None     # Điều kiện kinh tế
    
    # 6. Quản trị & Kinh doanh (Governance & Business)
    business_score: Optional[float] = None          # 0-100
    management_quality: Optional[float] = None      # Chất lượng quản lý
    competitive_position: Optional[float] = None    # Vị thế cạnh tranh
    esg_score: Optional[float] = None               # Điểm ESG
    
    # Phân loại rủi ro - lợi nhuận
    risk_return_profile: Optional[str] = None       # "High Risk High Return", "Medium Risk Medium Return", etc.
    investment_style: Optional[str] = None          # "Growth", "Value", "Dividend", "Speculative"
    
    # Phù hợp với
    suitable_for: Optional[List[str]] = None        # "Long-term investor", "Day trader", "Risk-averse", etc.
    
    # So sánh
    percentile_in_sector: Optional[float] = None    # Vị trí % trong ngành
    percentile_in_market: Optional[float] = None    # Vị trí % trong thị trường
    
    # Thay đổi điểm
    score_change_1m: Optional[float] = None         # Thay đổi điểm 1 tháng
    score_change_3m: Optional[float] = None         # Thay đổi điểm 3 tháng
    score_trend: Optional[str] = None               # "Improving", "Stable", "Declining"


class AIModelPerformance(BaseModel):
    """Hiệu suất của model AI - Tracking accuracy"""
    model_version: str
    evaluation_date: date
    evaluation_period: str              # "1 Month", "3 Months", "6 Months", "1 Year"
    
    # Độ chính xác dự đoán giá
    price_prediction_accuracy: Optional[float] = None   # % dự đoán đúng
    mae: Optional[float] = None                         # Mean Absolute Error
    rmse: Optional[float] = None                        # Root Mean Square Error
    
    # Độ chính xác dự đoán xu hướng
    trend_prediction_accuracy: Optional[float] = None   # % dự đoán đúng xu hướng
    uptrend_accuracy: Optional[float] = None
    downtrend_accuracy: Optional[float] = None
    
    # Độ chính xác khuyến nghị
    recommendation_accuracy: Optional[float] = None     # % khuyến nghị đúng
    buy_signal_success_rate: Optional[float] = None
    sell_signal_success_rate: Optional[float] = None
    
    # Performance metrics
    average_return: Optional[float] = None              # Lợi nhuận trung bình theo khuyến nghị (%)
    sharpe_ratio: Optional[float] = None                # Sharpe ratio
    win_rate: Optional[float] = None                    # Tỷ lệ thắng (%)
    
    # Confidence calibration
    high_confidence_accuracy: Optional[float] = None    # Độ chính xác khi confidence cao
    low_confidence_accuracy: Optional[float] = None     # Độ chính xác khi confidence thấp
    
    # Improvement areas
    weak_areas: Optional[List[str]] = None              # Các khía cạnh cần cải thiện
    strong_areas: Optional[List[str]] = None            # Các khía cạnh mạnh


class TradingSignal(BaseModel):
    """Tín hiệu giao dịch - Cụ thể cho việc mua/bán"""
    symbol: str
    signal_date: datetime
    signal_type: str                    # "Buy", "Sell", "Hold"
    signal_strength: str                # "Strong", "Moderate", "Weak"
    
    # Thông tin giá
    current_price: float
    target_price: Optional[float] = None
    stop_loss: Optional[float] = None
    
    # Kỳ vọng
    expected_return: Optional[float] = None             # % lợi nhuận kỳ vọng
    expected_holding_period: Optional[str] = None       # "1-7 days", "1-4 weeks", "1-3 months"
    
    # Lý do
    signal_reasons: List[str]                           # Lý do phát tín hiệu
    technical_reasons: Optional[List[str]] = None
    fundamental_reasons: Optional[List[str]] = None
    
    # Risk management
    position_size_suggestion: Optional[str] = None      # "5-10%", "10-20%", etc.
    risk_reward_ratio: Optional[float] = None           # Tỷ lệ risk/reward
    
    # Validity
    signal_valid_until: Optional[datetime] = None       # Tín hiệu có hiệu lực đến khi nào
    is_active: bool = True                              # Tín hiệu còn active không
