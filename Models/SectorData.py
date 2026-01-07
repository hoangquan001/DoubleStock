from pydantic import BaseModel
from typing import Optional, List
from datetime import date

class SectorData(BaseModel):
    """Dữ liệu ngành - Hiệu suất và xu hướng ngành công nghiệp"""
    sector_name: str                    # "Banking", "Real Estate", "Technology", "Energy", "Healthcare", etc.
    report_date: date
    
    # Chỉ số ngành
    sector_index: Optional[float] = None            # Chỉ số ngành
    sector_index_change: Optional[float] = None     # Thay đổi chỉ số (%)
    
    # Định giá ngành
    average_pe_ratio: Optional[float] = None        # P/E trung bình ngành
    average_pb_ratio: Optional[float] = None        # P/B trung bình ngành
    average_roe: Optional[float] = None             # ROE trung bình ngành (%)
    average_profit_margin: Optional[float] = None   # Biên lợi nhuận trung bình (%)
    
    # Tăng trưởng
    revenue_growth_yoy: Optional[float] = None      # Tăng trưởng doanh thu ngành (%)
    profit_growth_yoy: Optional[float] = None       # Tăng trưởng lợi nhuận ngành (%)
    projected_growth_rate: Optional[float] = None   # Tăng trưởng dự kiến (%)
    
    # Quy mô thị trường
    market_size: Optional[float] = None             # Quy mô thị trường (tỷ VND)
    total_market_cap: Optional[float] = None        # Tổng vốn hóa ngành (tỷ VND)
    number_of_companies: Optional[int] = None       # Số công ty niêm yết
    
    # Cạnh tranh
    market_concentration: Optional[str] = None      # "High", "Medium", "Low" (độ tập trung)
    top_players_market_share: Optional[float] = None # % thị phần của Top 3 (%)
    
    # Xu hướng
    trend: Optional[str] = None                     # "Expanding", "Stable", "Contracting"
    investment_sentiment: Optional[str] = None      # "Bullish", "Neutral", "Bearish"
    
    # Rủi ro & Cơ hội
    key_opportunities: Optional[List[str]] = None   # Cơ hội chính
    key_risks: Optional[List[str]] = None           # Rủi ro chính
    regulatory_environment: Optional[str] = None    # "Favorable", "Neutral", "Restrictive"


class IndustryComparison(BaseModel):
    """So sánh công ty với ngành"""
    symbol: str
    sector_name: str
    report_date: date
    
    # So sánh định giá
    company_pe: Optional[float] = None
    sector_avg_pe: Optional[float] = None
    pe_percentile: Optional[float] = None           # Vị trí % trong ngành
    
    company_pb: Optional[float] = None
    sector_avg_pb: Optional[float] = None
    pb_percentile: Optional[float] = None
    
    # So sánh hiệu quả
    company_roe: Optional[float] = None
    sector_avg_roe: Optional[float] = None
    roe_percentile: Optional[float] = None
    
    company_profit_margin: Optional[float] = None
    sector_avg_profit_margin: Optional[float] = None
    margin_percentile: Optional[float] = None
    
    # So sánh tăng trưởng
    company_revenue_growth: Optional[float] = None
    sector_avg_revenue_growth: Optional[float] = None
    
    company_profit_growth: Optional[float] = None
    sector_avg_profit_growth: Optional[float] = None
    
    # Kết luận
    competitive_position: Optional[str] = None      # "Leader", "Above Average", "Average", "Below Average"
    market_share: Optional[float] = None            # Thị phần công ty trong ngành (%)


class SectorCycle(BaseModel):
    """Chu kỳ ngành - Giai đoạn phát triển"""
    sector_name: str
    report_date: date
    
    # Chu kỳ kinh tế
    cycle_stage: str                    # "Early Expansion", "Late Expansion", "Early Contraction", "Late Contraction"
    duration_months: Optional[int] = None           # Thời gian trong giai đoạn hiện tại
    
    # Đặc điểm giai đoạn
    typical_performance: Optional[str] = None       # "Outperform", "In-line", "Underperform"
    volatility: Optional[str] = None                # "High", "Medium", "Low"
    
    # Yếu tố ảnh hưởng
    key_drivers: Optional[List[str]] = None         # Động lực chính
    sensitivity_to_rates: Optional[str] = None      # Nhạy cảm với lãi suất: "High", "Medium", "Low"
    sensitivity_to_economy: Optional[str] = None    # Nhạy cảm với kinh tế: "Cyclical", "Defensive"


class SectorNews(BaseModel):
    """Tin tức ngành quan trọng"""
    sector_name: str
    news_date: date
    title: str
    summary: Optional[str] = None
    
    # Phân loại
    news_type: str                      # "Regulation", "Technology", "Market", "M&A", "Investment"
    impact_level: Optional[str] = None  # "High", "Medium", "Low"
    sentiment: Optional[str] = None     # "Positive", "Negative", "Neutral"
    
    # Công ty liên quan
    affected_companies: Optional[List[str]] = None
