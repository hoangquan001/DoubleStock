from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime

class SentimentData(BaseModel):
    """Dữ liệu tâm lý thị trường - Sentiment từ nhiều nguồn"""
    symbol: str
    analysis_date: date
    
    # Sentiment tổng hợp
    overall_sentiment: str              # "Very Positive", "Positive", "Neutral", "Negative", "Very Negative"
    sentiment_score: float              # -1.0 đến 1.0 (negative to positive)
    confidence_level: Optional[float] = None  # Độ tin cậy (0-1)
    
    # Phân tích theo nguồn
    news_sentiment: Optional[float] = None          # Sentiment từ tin tức (-1 to 1)
    social_sentiment: Optional[float] = None        # Sentiment từ social media (-1 to 1)
    analyst_sentiment: Optional[float] = None       # Sentiment từ analyst (-1 to 1)
    
    # Thống kê
    total_mentions: Optional[int] = None            # Tổng số lần nhắc đến
    positive_mentions: Optional[int] = None         # Số mention tích cực
    negative_mentions: Optional[int] = None         # Số mention tiêu cực
    neutral_mentions: Optional[int] = None          # Số mention trung lập
    
    # Xu hướng
    sentiment_trend: Optional[str] = None           # "Improving", "Stable", "Declining"
    sentiment_change_7d: Optional[float] = None     # Thay đổi sentiment 7 ngày
    sentiment_change_30d: Optional[float] = None    # Thay đổi sentiment 30 ngày


class NewsAnalysis(BaseModel):
    """Phân tích tin tức - Từ báo chí, website tài chính"""
    symbol: str
    news_date: datetime
    
    # Thông tin bài viết
    title: str
    source: str                         # "VnExpress", "CafeF", "Bloomberg", "Reuters"
    url: Optional[str] = None
    summary: Optional[str] = None
    
    # Phân tích sentiment
    sentiment: str                      # "Positive", "Negative", "Neutral"
    sentiment_score: float              # -1 to 1
    
    # Phân loại
    news_category: Optional[str] = None # "Earnings", "M&A", "Product", "Scandal", "General"
    impact_estimation: Optional[str] = None # "High", "Medium", "Low"
    
    # Keywords & Topics
    keywords: Optional[List[str]] = None
    main_topics: Optional[List[str]] = None
    
    # Engagement
    views: Optional[int] = None
    shares: Optional[int] = None
    comments: Optional[int] = None


class SocialMediaSentiment(BaseModel):
    """Sentiment từ mạng xã hội - Facebook, Twitter, Reddit, StockTwits"""
    symbol: str
    analysis_date: date
    platform: str                       # "Facebook", "Twitter", "Reddit", "StockTwits", "Discord"
    
    # Sentiment tổng hợp
    sentiment_score: float              # -1 to 1
    bullish_percent: Optional[float] = None     # % người bullish
    bearish_percent: Optional[float] = None     # % người bearish
    
    # Engagement metrics
    total_posts: int                            # Tổng số bài đăng
    total_interactions: Optional[int] = None    # Tổng lượt tương tác (like, comment, share)
    reach: Optional[int] = None                 # Lượng người tiếp cận
    
    # Trending
    is_trending: Optional[bool] = None          # Đang trending hay không
    trend_velocity: Optional[float] = None      # Tốc độ trending (% change/hour)
    
    # Top keywords
    trending_keywords: Optional[List[str]] = None
    hashtags: Optional[List[str]] = None


class AnalystRating(BaseModel):
    """Đánh giá từ nhà phân tích - Research reports"""
    symbol: str
    report_date: date
    analyst_firm: str                   # "SSI", "VNDirect", "Goldman Sachs", "Morgan Stanley"
    analyst_name: Optional[str] = None
    
    # Khuyến nghị
    recommendation: str                 # "Strong Buy", "Buy", "Hold", "Sell", "Strong Sell"
    previous_recommendation: Optional[str] = None
    
    # Target price
    target_price: Optional[float] = None        # Giá mục tiêu
    current_price: Optional[float] = None       # Giá hiện tại
    upside_potential: Optional[float] = None    # % upside potent ial
    
    # Đánh giá chi tiết
    rating_score: Optional[float] = None        # 1-5 score
    confidence_level: Optional[str] = None      # "High", "Medium", "Low"
    
    # Dự báo tài chính
    eps_forecast: Optional[float] = None        # EPS dự báo
    revenue_forecast: Optional[float] = None    # Doanh thu dự báo
    
    # Lý do
    key_points: Optional[List[str]] = None      # Điểm nổi bật
    risks_mentioned: Optional[List[str]] = None # Rủi ro được nêu


class AnalystConsensus(BaseModel):
    """Consensus của các nhà phân tích"""
    symbol: str
    report_date: date
    
    # Số lượng analyst
    total_analysts: int                         # Tổng số analyst
    
    # Khuyến nghị consensus
    strong_buy_count: Optional[int] = None
    buy_count: Optional[int] = None
    hold_count: Optional[int] = None
    sell_count: Optional[int] = None
    strong_sell_count: Optional[int] = None
    
    consensus_rating: Optional[str] = None      # "Buy", "Hold", "Sell"
    average_rating_score: Optional[float] = None # 1-5 average
    
    # Target price consensus
    average_target_price: Optional[float] = None
    high_target_price: Optional[float] = None
    low_target_price: Optional[float] = None
    median_target_price: Optional[float] = None
    
    # EPS consensus
    consensus_eps: Optional[float] = None
    eps_revision_trend: Optional[str] = None    # "Up", "Stable", "Down"


class InvestorConfidence(BaseModel):
    """Niềm tin nhà đầu tư - Investor sentiment indicators"""
    report_date: date
    
    # Chỉ số tâm lý
    fear_greed_index: Optional[float] = None    # 0-100 (Fear to Greed)
    put_call_ratio: Optional[float] = None      # Tỷ lệ Put/Call options
    
    # Dòng vốn
    retail_inflow: Optional[float] = None       # Dòng vốn nhà đầu tư cá nhân (tỷ VND)
    institutional_inflow: Optional[float] = None # Dòng vốn tổ chức (tỷ VND)
    foreign_inflow: Optional[float] = None      # Dòng vốn nước ngoài (tỷ VND)
    
    # Hành vi giao dịch
    margin_debt: Optional[float] = None         # Nợ margin (tỷ VND)
    margin_debt_change: Optional[float] = None  # Thay đổi nợ margin (%)
    
    # Sentiment chung
    market_sentiment: Optional[str] = None      # "Extremely Bullish", "Bullish", "Neutral", "Bearish", "Extremely Bearish"
    volatility_index: Optional[float] = None    # Chỉ số biến động (VIX-style)
