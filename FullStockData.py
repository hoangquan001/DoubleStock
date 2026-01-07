from pydantic import BaseModel
from typing import Optional, List
from datetime import date

# Import các model
from Models.CompanyInfo import CompanyInfo
from Models.FinancialReport import FinancialReport
from Models.BusinessProfile import BusinessProfile, CompetitiveAnalysis, SWOT, RiskAssessment, ESGScore
from Models.Shareholder import ShareholderStructure
from Models.CorporateEvent import CorporateEvent
from Models.MarketData import MarketData
from Models.Trading import ForeignTrading, ProprietaryTrading
from Models.SectorData import SectorData, IndustryComparison, SectorCycle
from Models.SentimentData import SentimentData, NewsAnalysis, SocialMediaSentiment, AnalystRating, AnalystConsensus, InvestorConfidence
from Models.MacroEconomic import MacroEconomicData
from Models.PoliticalEvent import PoliticalEvent, TaxPolicy, RegulatoryChange, TradeAgreement, GeopoliticalEvent
from Models.SocialTrend import SocialTrend, DemographicData, ConsumerBehavior, TechnologyAdoption, EnvironmentalTrend
from Models.AIPrediction import AIPrediction, StockScore, TradingSignal, AIModelPerformance
from Models.AdvancedTrading import (
    InsiderTrading, InstitutionalHolding, InstitutionalFlow, BlockTrade, 
    ShortInterest, SupplyChainData, CompetitorTracking, MarketMicrostructure
)
from Models.AdvancedAnalytics import (
    AnomalyDetection, MarketManipulationSignal, PriceTargetTracking,
    CatalystCalendar, CorrelationMatrix, EarningsSurprise,
    RelativeStrengthAnalysis, SmartMoneyIndicator
)
from Models.DeepAnalysis import (
    MarketRegime, IntermarketAnalysis, SeasonalityPattern, LiquidityProfile,
    ValueChainPosition, EarningsQuality, CyclePosition, CompetitiveAdvantageScore
)


class StockFullData(BaseModel):
    """
    Model tổng hợp toàn bộ dữ liệu phân tích chứng khoán
    Bao gồm các khía cạnh: Tài chính, Thị trường, Vĩ mô, Chính trị, Xã hội, Sentiment, AI
    """
    # Thông tin cơ bản
    symbol: str
    last_updated: date
    
    # 1. THÔNG TIN CÔNG TY & KINH DOANH
    company_info: CompanyInfo
    business_profile: BusinessProfile
    competitive_analysis: Optional[CompetitiveAnalysis] = None
    swot_analysis: Optional[SWOT] = None
    risk_assessment: Optional[RiskAssessment] = None
    esg_score: Optional[ESGScore] = None
    
    # 2. DỮ LIỆU TÀI CHÍNH
    financial_reports: List[FinancialReport]
    
    # 3. CƠ CẤU SỞ HỮU & SỰ KIỆN CÔNG TY
    shareholder_structure: Optional[ShareholderStructure] = None
    corporate_events: Optional[List[CorporateEvent]] = None
    
    # 4. DỮ LIỆU THỊ TRƯỜNG & GIAO DỊCH
    market_data: List[MarketData]
    foreign_trading: Optional[List[ForeignTrading]] = None
    proprietary_trading: Optional[List[ProprietaryTrading]] = None
    
    # 5. PHÂN TÍCH NGÀNH
    sector_data: Optional[SectorData] = None
    industry_comparison: Optional[IndustryComparison] = None
    sector_cycle: Optional[SectorCycle] = None
    
    # 6. TÂM LÝ THỊ TRƯỜNG (SENTIMENT)
    sentiment_data: Optional[SentimentData] = None
    news_analysis: Optional[List[NewsAnalysis]] = None
    social_sentiment: Optional[List[SocialMediaSentiment]] = None
    analyst_ratings: Optional[List[AnalystRating]] = None
    analyst_consensus: Optional[AnalystConsensus] = None
    investor_confidence: Optional[InvestorConfidence] = None
    
    # 7. YẾU TỐ VĨ MÔ (MACRO)
    macro_data: Optional[MacroEconomicData] = None
    
    # 8. YẾU TỐ CHÍNH TRỊ
    political_events: Optional[List[PoliticalEvent]] = None
    tax_policies: Optional[List[TaxPolicy]] = None
    regulatory_changes: Optional[List[RegulatoryChange]] = None
    trade_agreements: Optional[List[TradeAgreement]] = None
    geopolitical_events: Optional[List[GeopoliticalEvent]] = None
    
    # 9. XU HƯỚNG XÃ HỘI & VĂN HÓA
    social_trends: Optional[List[SocialTrend]] = None
    demographic_data: Optional[DemographicData] = None
    consumer_behavior: Optional[ConsumerBehavior] = None
    technology_adoption: Optional[List[TechnologyAdoption]] = None
    environmental_trends: Optional[List[EnvironmentalTrend]] = None
    
    # 10. DỰ ĐOÁN & PHÂN TÍCH AI
    ai_predictions: Optional[List[AIPrediction]] = None
    stock_score: Optional[StockScore] = None
    trading_signals: Optional[List[TradingSignal]] = None
    model_performance: Optional[AIModelPerformance] = None
    
    # 11. ADVANCED TRADING DATA (Dữ liệu giao dịch nâng cao)
    insider_trading: Optional[List[InsiderTrading]] = None
    institutional_holdings: Optional[List[InstitutionalHolding]] = None
    institutional_flow: Optional[InstitutionalFlow] = None
    block_trades: Optional[List[BlockTrade]] = None
    short_interest: Optional[ShortInterest] = None
    supply_chain_data: Optional[SupplyChainData] = None
    competitor_tracking: Optional[List[CompetitorTracking]] = None
    market_microstructure: Optional[MarketMicrostructure] = None
    
    # 12. ADVANCED ANALYTICS (Phân tích nâng cao)
    anomaly_detections: Optional[List[AnomalyDetection]] = None
    manipulation_signals: Optional[List[MarketManipulationSignal]] = None
    price_targets: Optional[PriceTargetTracking] = None
    catalyst_calendar: Optional[List[CatalystCalendar]] = None
    correlation_matrix: Optional[CorrelationMatrix] = None
    earnings_surprises: Optional[List[EarningsSurprise]] = None
    relative_strength: Optional[RelativeStrengthAnalysis] = None
    smart_money_indicator: Optional[SmartMoneyIndicator] = None
    
    # 13. DEEP ANALYSIS (Phân tích sâu)
    market_regime: Optional[MarketRegime] = None
    intermarket_analysis: Optional[IntermarketAnalysis] = None
    seasonality_pattern: Optional[SeasonalityPattern] = None
    liquidity_profile: Optional[LiquidityProfile] = None
    value_chain_position: Optional[ValueChainPosition] = None
    earnings_quality: Optional[EarningsQuality] = None
    cycle_position: Optional[CyclePosition] = None
    competitive_advantage: Optional[CompetitiveAdvantageScore] = None
    
    # RELATIONSHIPS & REFERENCES (Liên kết giữa các models)
    related_stocks: Optional[List[str]] = None          # Cổ phiếu liên quan
    peer_group: Optional[List[str]] = None              # Nhóm cổ phiếu cùng ngành
    influenced_by: Optional[List[str]] = None           # Bị ảnh hưởng bởi (stocks, indices, commodities)
