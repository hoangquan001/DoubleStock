from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime

class InsiderTrading(BaseModel):
    """Giao dịch nội bộ - Tín hiệu quan trọng từ người trong cuộc"""
    symbol: str
    transaction_date: date
    
    # Thông tin người giao dịch
    insider_name: str
    insider_position: str               # "CEO", "CFO", "Board Member", "Major Shareholder"
    relationship: str                   # "Director", "Officer", "10% Owner"
    
    # Chi tiết giao dịch
    transaction_type: str               # "Buy", "Sell", "Gift", "Exercise Options"
    shares_traded: int
    price_per_share: float
    total_value: float
    
    # Sau giao dịch
    shares_owned_after: int
    ownership_percent_after: float
    
    # Phân tích
    transaction_size: str               # "Small", "Medium", "Large", "Very Large"
    is_significant: bool                # Có quan trọng không?
    sentiment_signal: str               # "Bullish", "Bearish", "Neutral"
    
    # Context
    reason_stated: Optional[str] = None         # Lý do công bố (nếu có)
    days_before_earnings: Optional[int] = None  # Bao nhiêu ngày trước công bố kết quả
    stock_price_at_transaction: float
    
    # Pattern analysis
    is_clustered: Optional[bool] = None         # Có nhiều insider cùng giao dịch?
    cluster_direction: Optional[str] = None     # "All buying", "All selling", "Mixed"


class InstitutionalHolding(BaseModel):
    """Sở hữu tổ chức - Ảnh hưởng lớn đến giá"""
    symbol: str
    report_date: date
    
    # Thông tin tổ chức
    institution_name: str
    institution_type: str               # "Mutual Fund", "Pension Fund", "Hedge Fund", "Insurance", "Bank"
    
    # Sở hữu
    shares_held: int
    ownership_percent: float
    market_value: float                 # Giá trị nắm giữ (tỷ VND)
    
    # Thay đổi
    change_in_shares: Optional[int] = None          # Thay đổi số cổ phiếu
    change_percent: Optional[float] = None          # % thay đổi
    change_type: Optional[str] = None               # "Increase", "Decrease", "No Change"
    
    # Vị thế
    is_top_holder: bool                             # Có phải top holder không?
    portfolio_weight: Optional[float] = None        # % trong danh mục của tổ chức
    
    # Phân tích
    holding_period: Optional[str] = None            # "Long-term", "Medium-term", "Short-term"
    conviction_level: Optional[str] = None          # "High", "Medium", "Low"
    activity_trend: Optional[str] = None            # "Accumulating", "Distributing", "Holding"


class InstitutionalFlow(BaseModel):
    """Dòng vốn tổ chức - Theo dõi smart money"""
    symbol: str
    date: date
    
    # Dòng vốn theo loại tổ chức
    mutual_fund_flow: Optional[float] = None        # tỷ VND
    pension_fund_flow: Optional[float] = None
    hedge_fund_flow: Optional[float] = None
    insurance_flow: Optional[float] = None
    bank_flow: Optional[float] = None
    
    # Tổng hợp
    total_institutional_flow: float                 # Tổng dòng vốn tổ chức
    institutional_buy_volume: int
    institutional_sell_volume: int
    net_institutional_volume: int
    
    # Phân tích
    institutional_ownership_change: float           # Thay đổi % sở hữu
    smart_money_signal: str                         # "Strong Buy", "Buy", "Neutral", "Sell", "Strong Sell"
    confidence_score: float                         # 0-1
    
    # So sánh
    retail_flow: Optional[float] = None             # Dòng vốn nhà đầu tư cá nhân
    institutional_vs_retail_ratio: Optional[float] = None


class BlockTrade(BaseModel):
    """Giao dịch thỏa thuận lớn - Deal lớn ngoài sàn"""
    symbol: str
    trade_date: date
    
    # Chi tiết giao dịch
    volume: int                         # Khối lượng
    price: float                        # Giá thỏa thuận
    total_value: float                  # Giá trị (tỷ VND)
    
    # Các bên
    buyer_type: Optional[str] = None    # "Institution", "Individual", "Foreign", "Unknown"
    seller_type: Optional[str] = None
    
    # Phân tích
    price_vs_market: float              # % so với giá thị trường
    is_premium: bool                    # Có phí premium không?
    is_discount: bool                   # Có discount không?
    
    size_category: str                  # "Large", "Very Large", "Mega"
    percent_of_daily_volume: float      # % so với khối lượng giao dịch ngày
    
    # Tín hiệu
    signal: str                         # "Bullish", "Bearish", "Neutral"
    potential_impact: str               # "High", "Medium", "Low"
    
    # Context
    days_to_earnings: Optional[int] = None
    is_near_catalyst: Optional[bool] = None


class ShortInterest(BaseModel):
    """Lãi suất bán khống - Sentiment indicator"""
    symbol: str
    report_date: date
    
    # Short data
    short_volume: int                               # Khối lượng bán khống
    short_percent_of_float: float                   # % của free float
    short_ratio: float                              # Days to cover (short volume / avg daily volume)
    
    # Thay đổi
    change_in_short_interest: Optional[float] = None    # % thay đổi
    change_direction: Optional[str] = None              # "Increase", "Decrease"
    
    # Phân tích
    short_interest_level: str                       # "Very High", "High", "Medium", "Low", "Very Low"
    short_squeeze_potential: str                    # "High", "Medium", "Low"
    sentiment_implication: str                      # "Very Bearish", "Bearish", "Neutral"
    
    # Context
    utilization_rate: Optional[float] = None        # Tỷ lệ sử dụng margin (%)
    borrow_cost: Optional[float] = None             # Chi phí vay cổ phiếu để short (%)


class SupplyChainData(BaseModel):
    """Dữ liệu chuỗi cung ứng - Rủi ro và cơ hội"""
    symbol: str
    analysis_date: date
    
    # Upstream (Nhà cung cấp)
    key_suppliers: List[str]                        # Nhà cung cấp chính
    supplier_concentration: str                     # "High", "Medium", "Low"
    supplier_dependency: float                      # Độ phụ thuộc (0-100)
    supplier_diversification_score: float           # Điểm đa dạng hóa
    
    # Downstream (Khách hàng)
    key_customers: List[str]
    customer_concentration: str
    top_3_customer_revenue_percent: Optional[float] = None
    customer_retention_rate: Optional[float] = None
    
    # Rủi ro chuỗi cung ứng
    supply_chain_risk_score: float                  # 0-100 (càng cao càng rủi ro)
    geographic_risk: Optional[str] = None           # "High", "Medium", "Low"
    geopolitical_exposure: Optional[List[str]] = None   # Các khu vực rủi ro
    
    # Resilience (Khả năng phục hồi)
    supply_chain_resilience_score: float            # 0-100
    inventory_days: Optional[int] = None            # Số ngày tồn kho
    alternative_suppliers: Optional[int] = None     # Số nhà cung cấp thay thế
    
    # Disruption impact
    recent_disruptions: Optional[List[str]] = None  # Gián đoạn gần đây
    estimated_impact: Optional[str] = None          # "High", "Medium", "Low", "None"
    recovery_time: Optional[str] = None             # Thời gian phục hồi dự kiến


class CompetitorTracking(BaseModel):
    """Theo dõi đối thủ cạnh tranh real-time"""
    symbol: str                         # Công ty đang phân tích
    competitor_symbol: str              # Đối thủ
    tracking_date: date
    
    # So sánh performance
    company_stock_return_1m: float      # % return 1 tháng
    competitor_stock_return_1m: float
    relative_performance: float         # Company vs Competitor
    
    company_stock_return_3m: float
    competitor_stock_return_3m: float
    
    company_stock_return_1y: float
    competitor_stock_return_1y: float
    
    # So sánh fundamental
    company_pe: Optional[float] = None
    competitor_pe: Optional[float] = None
    pe_premium_discount: Optional[float] = None     # % premium/(discount)
    
    company_revenue_growth: Optional[float] = None
    competitor_revenue_growth: Optional[float] = None
    
    company_profit_margin: Optional[float] = None
    competitor_profit_margin: Optional[float] = None
    
    # Market share trend
    company_market_share: Optional[float] = None
    competitor_market_share: Optional[float] = None
    market_share_change: Optional[str] = None       # "Gaining", "Losing", "Stable"
    
    # Competitive actions
    recent_competitor_actions: Optional[List[str]] = None   # Hành động gần đây của đối thủ
    threat_level: Optional[str] = None              # "High", "Medium", "Low"
    
    # Recommendation
    competitive_position: str                       # "Strengthening", "Weakening", "Stable"
    action_required: Optional[str] = None           # "Monitor closely", "No action", "Reassess position"


class MarketMicrostructure(BaseModel):
    """Cấu trúc vi mô thị trường - Dữ liệu sâu về trading"""
    symbol: str
    date: date
    
    # Order book depth
    bid_depth_1: Optional[int] = None               # Khối lượng giá mua 1
    bid_depth_2: Optional[int] = None
    bid_depth_3: Optional[int] = None
    ask_depth_1: Optional[int] = None               # Khối lượng giá bán 1
    ask_depth_2: Optional[int] = None
    ask_depth_3: Optional[int] = None
    
    total_bid_volume: int                           # Tổng KL đặt mua
    total_ask_volume: int                           # Tổng KL đặt bán
    bid_ask_ratio: float                            # Tỷ lệ mua/bán
    
    # Spread
    bid_price: float
    ask_price: float
    spread: float                                   # Ask - Bid
    spread_percent: float                           # % spread
    
    # Trade analysis
    total_trades: int                               # Số lệnh khớp
    average_trade_size: float
    large_trades_count: Optional[int] = None        # Số lệnh lớn
    large_trades_percent: Optional[float] = None    # % khối lượng từ lệnh lớn
    
    # Order imbalance
    buy_initiated_volume: Optional[int] = None      # Khối lượng do lệnh mua chủ động
    sell_initiated_volume: Optional[int] = None     # Khối lượng do lệnh bán chủ động
    order_imbalance: Optional[float] = None         # (Buy - Sell) / (Buy + Sell)
    
    # Liquidity metrics
    liquidity_score: float                          # 0-100
    price_impact: Optional[float] = None            # Tác động giá khi giao dịch lớn
    
    # Signals
    buying_pressure: str                            # "Strong", "Moderate", "Weak"
    selling_pressure: str
    market_sentiment_signal: str                    # "Bullish", "Neutral", "Bearish"
