"""
Example usage of Stock Analysis Models
Demo cách sử dụng các models để phân tích cổ phiếu
"""

from datetime import date, datetime
from Models import (
    CompanyInfo,
    FinancialReport,
    MarketData,
    SentimentData,
    NewsAnalysis,
    AnalystRating,
    MacroEconomicData,
    SectorData,
    BusinessProfile,
    AIPrediction,
    StockScore,
    TradingSignal,
    SocialTrend,
    PoliticalEvent
)


def example_vnm_analysis():
    """Ví dụ phân tích cổ phiếu VNM (Vinamilk)"""
    
    # 1. THÔNG TIN CÔNG TY
    company = CompanyInfo(
        symbol="VNM",
        company_name="Công ty Cổ phần Sữa Việt Nam",
        short_name="Vinamilk",
        industry="Thực phẩm & Đồ uống",
        sub_industry="Sữa và các sản phẩm từ sữa",
        exchange="HOSE",
        headquarters="TP. Hồ Chí Minh",
        website="https://www.vinamilk.com.vn",
        ceo="Mai Kiều Liên",
        founded_date=date(1976, 1, 20),
        employees=10000,
        listing_date=date(2006, 1, 19)
    )
    print(f"✅ Company: {company.company_name} ({company.symbol})")
    
    # 2. BÁO CÁO TÀI CHÍNH Q4/2024
    financial = FinancialReport(
        symbol="VNM",
        report_date=date(2024, 12, 31),
        period="Q4",
        year=2024,
        revenue=65000,  # tỷ VND
        gross_profit=22000,
        net_profit=12000,
        total_assets=90000,
        equity=60000,
        eps=4500,  # VND
        roe=25.5,  # %
        roa=15.2,
        gross_margin=33.8,
        net_margin=18.5,
        pe_ratio=18.5,
        pb_ratio=5.8,
        revenue_growth_yoy=8.5,
        profit_growth_yoy=10.2
    )
    print(f"💰 Financial: Revenue={financial.revenue}B, Net Profit={financial.net_profit}B, ROE={financial.roe}%")
    
    # 3. DỮ LIỆU THỊ TRƯỜNG
    market = MarketData(
        symbol="VNM",
        date=date.today(),
        open_price=78000,
        high_price=79500,
        low_price=77500,
        close_price=79000,
        volume=5500000,
        value=435,  # tỷ VND
        price_change=1000,
        price_change_percent=1.28,
        sma_20=77500,
        sma_50=76000,
        sma_200=75000,
        rsi_14=58.5,
        macd=150,
        macd_signal=100,
        market_cap=165000,  # tỷ VND
        shares_outstanding=2100000000
    )
    print(f"📈 Market: Price={market.close_price:,}, Volume={market.volume:,}, RSI={market.rsi_14}")
    
    # 4. SENTIMENT & TIN TỨC
    sentiment = SentimentData(
        symbol="VNM",
        analysis_date=date.today(),
        overall_sentiment="Positive",
        sentiment_score=0.65,
        news_sentiment=0.70,
        social_sentiment=0.60,
        analyst_sentiment=0.68,
        total_mentions=450,
        positive_mentions=280,
        negative_mentions=70,
        neutral_mentions=100,
        sentiment_trend="Improving"
    )
    print(f"🧠 Sentiment: {sentiment.overall_sentiment} (Score: {sentiment.sentiment_score})")
    
    # News example
    news = NewsAnalysis(
        symbol="VNM",
        news_date=datetime(2024, 10, 30, 10, 30),
        title="Vinamilk công bố kết quả kinh doanh quý 4 tăng trưởng ấn tượng",
        source="CafeF",
        summary="Doanh thu tăng 8.5%, lợi nhuận sau thuế tăng 10.2% so với cùng kỳ năm trước",
        sentiment="Positive",
        sentiment_score=0.82,
        news_category="Earnings",
        impact_estimation="High",
        keywords=["earnings", "growth", "profit", "Q4"],
        views=15000,
        shares=850
    )
    print(f"📰 News: {news.title[:50]}... (Sentiment: {news.sentiment_score})")
    
    # Analyst Rating
    analyst = AnalystRating(
        symbol="VNM",
        report_date=date(2024, 10, 28),
        analyst_firm="SSI Research",
        analyst_name="Nguyễn Văn A",
        recommendation="Buy",
        target_price=85000,
        current_price=79000,
        upside_potential=7.6,
        rating_score=4.2,
        confidence_level="High",
        eps_forecast=4800,
        key_points=[
            "Tăng trưởng doanh thu ổn định",
            "Biên lợi nhuận cao",
            "Thị phần dẫn đầu",
            "Chiến lược mở rộng thị trường"
        ]
    )
    print(f"👨‍💼 Analyst: {analyst.recommendation} - Target: {analyst.target_price:,} (+{analyst.upside_potential}%)")
    
    # 5. KINH TẾ VĨ MÔ
    macro = MacroEconomicData(
        country="Vietnam",
        report_date=date(2024, 9, 30),
        period="Q3",
        gdp_growth_rate=6.82,
        inflation_rate=3.15,
        interest_rate=4.5,
        exchange_rate_usd=24500,
        fdi_inflow=25.5,  # tỷ USD
        pmi_manufacturing=52.5,
        unemployment_rate=2.25,
        credit_growth=12.5,
        vn_index=1280.5,
        consumer_confidence=105.5
    )
    print(f"🌍 Macro: GDP Growth={macro.gdp_growth_rate}%, Inflation={macro.inflation_rate}%, PMI={macro.pmi_manufacturing}")
    
    # 6. PHÂN TÍCH NGÀNH
    sector = SectorData(
        sector_name="Food & Beverage",
        report_date=date(2024, 10, 31),
        sector_index=1450.5,
        sector_index_change=2.3,
        average_pe_ratio=21.5,
        average_roe=18.5,
        revenue_growth_yoy=9.5,
        market_size=250000,  # tỷ VND
        trend="Expanding",
        investment_sentiment="Bullish",
        key_opportunities=["Tăng trưởng thu nhập", "Đô thị hóa", "Thay đổi thói quen tiêu dùng"],
        key_risks=["Cạnh tranh tăng", "Giá nguyên liệu tăng"]
    )
    print(f"🏭 Sector: {sector.sector_name} - Growth={sector.revenue_growth_yoy}%, Sentiment={sector.investment_sentiment}")
    
    # 7. XU HƯỚNG XÃ HỘI
    social = SocialTrend(
        trend_date=date(2024, 10, 1),
        trend_type="Consumer",
        title="Tăng cường ý thức sức khỏe và dinh dưỡng",
        trend_stage="Growing",
        impact_horizon="Medium-term",
        affected_sectors=["Food & Beverage", "Healthcare"],
        adoption_rate=65.0,
        market_size_impact="Expanding"
    )
    print(f"👨‍👩‍👧‍👦 Social Trend: {social.title} - Adoption: {social.adoption_rate}%")
    
    # 8. HỒNG SƠ KINH DOANH
    business = BusinessProfile(
        symbol="VNM",
        last_updated=date.today(),
        business_model="B2C",
        main_products=["Sữa tươi", "Sữa bột", "Sữa chua", "Sữa đặc"],
        target_market="Vietnam và xuất khẩu",
        customer_segments=["Trẻ em", "Người lớn", "Người cao tuổi"],
        geographic_presence=["Việt Nam", "Cambodia", "Philippines", "New Zealand"],
        competitive_advantages=[
            "Thương hiệu mạnh nhất VN",
            "Mạng lưới phân phối rộng",
            "Công nghệ hiện đại",
            "Chất lượng cao"
        ],
        digital_transformation_status="Progressing"
    )
    print(f"💼 Business: Model={business.business_model}, Products={len(business.main_products)}")
    
    # 9. DỰ ĐOÁN AI
    prediction = AIPrediction(
        symbol="VNM",
        prediction_date=datetime.now(),
        model_version="v2.0",
        predicted_price_7d=80500,
        predicted_price_30d=83000,
        predicted_price_90d=87000,
        trend_prediction="Uptrend",
        trend_confidence=0.82,
        recommendation="Buy",
        recommendation_score=0.75,
        confidence_level=0.85,
        technical_score=78.0,
        fundamental_score=85.0,
        sentiment_score=72.0,
        overall_score=81.5,
        probability_up=68.0,
        probability_down=18.0,
        probability_sideways=14.0,
        support_levels=[76000, 74000, 72000],
        resistance_levels=[82000, 85000, 88000],
        suggested_entry_price=78000,
        suggested_stop_loss=74500,
        suggested_take_profit=[82000, 85000, 88000],
        risk_level="Medium",
        key_factors=[
            "Strong fundamentals with ROE 25%+",
            "Positive earnings growth",
            "Favorable sector trends",
            "Good sentiment momentum"
        ],
        positive_signals=["RSI showing strength", "MACD bullish crossover", "Volume increasing"],
        negative_signals=["Slight overbought on daily chart"]
    )
    print(f"🤖 AI Prediction: Trend={prediction.trend_prediction}, Confidence={prediction.trend_confidence}")
    print(f"   7d: {prediction.predicted_price_7d:,}, 30d: {prediction.predicted_price_30d:,}, 90d: {prediction.predicted_price_90d:,}")
    
    # 10. ĐIỂM TỔNG HỢP
    score = StockScore(
        symbol="VNM",
        score_date=date.today(),
        total_score=81.5,
        rating="Very Good",
        financial_score=85.0,
        valuation_score=78.0,
        technical_score=80.0,
        sentiment_score=82.0,
        macro_score=75.0,
        business_score=88.0,
        profitability_score=90.0,
        growth_score=82.0,
        liquidity_score=85.0,
        debt_score=88.0,
        pe_valuation="Fair",
        pb_valuation="Fair",
        risk_return_profile="Medium Risk Medium Return",
        investment_style="Value",
        suitable_for=["Long-term investor", "Dividend investor", "Conservative investor"],
        percentile_in_sector=75.0,
        percentile_in_market=70.0,
        score_trend="Improving"
    )
    print(f"⭐ Stock Score: {score.total_score}/100 - {score.rating}")
    print(f"   Financial: {score.financial_score}, Valuation: {score.valuation_score}")
    print(f"   Technical: {score.technical_score}, Sentiment: {score.sentiment_score}")
    
    # 11. TÍN HIỆU GIAO DỊCH
    signal = TradingSignal(
        symbol="VNM",
        signal_date=datetime.now(),
        signal_type="Buy",
        signal_strength="Strong",
        current_price=79000,
        target_price=85000,
        stop_loss=74500,
        expected_return=7.6,
        expected_holding_period="1-3 months",
        signal_reasons=[
            "Strong fundamentals with ROE > 25%",
            "Positive earnings surprise in Q4",
            "Sector showing strength",
            "Analyst consensus: Buy",
            "Technical breakout above SMA50"
        ],
        technical_reasons=["RSI bullish", "MACD crossover", "Volume surge"],
        fundamental_reasons=["Strong earnings growth", "High profitability", "Solid balance sheet"],
        position_size_suggestion="10-15%",
        risk_reward_ratio=2.5,
        is_active=True
    )
    print(f"🎯 Trading Signal: {signal.signal_type} ({signal.signal_strength})")
    print(f"   Entry: {signal.current_price:,}, Target: {signal.target_price:,}, Stop: {signal.stop_loss:,}")
    print(f"   Expected Return: {signal.expected_return}%, R/R Ratio: {signal.risk_reward_ratio}")
    
    # SUMMARY
    print("\n" + "="*80)
    print("📊 PHÂN TÍCH TỔNG HỢP VNM - VINAMILK")
    print("="*80)
    print(f"Điểm tổng hợp: {score.total_score}/100 - {score.rating}")
    print(f"Dự đoán xu hướng: {prediction.trend_prediction} (Confidence: {prediction.trend_confidence})")
    print(f"Khuyến nghị: {prediction.recommendation}")
    print(f"Tín hiệu giao dịch: {signal.signal_type} - {signal.signal_strength}")
    print(f"Giá mục tiêu: {signal.target_price:,} VND (+{signal.expected_return}%)")
    print(f"Risk/Reward: 1:{signal.risk_reward_ratio}")
    print(f"\nLý do chính:")
    for reason in signal.signal_reasons:
        print(f"  ✓ {reason}")
    print("="*80)


def example_multiple_stocks():
    """Ví dụ so sánh nhiều cổ phiếu"""
    
    stocks = {
        "VNM": {"name": "Vinamilk", "score": 81.5, "recommendation": "Buy"},
        "VIC": {"name": "Vingroup", "score": 75.0, "recommendation": "Hold"},
        "VHM": {"name": "Vinhomes", "score": 72.5, "recommendation": "Hold"},
        "HPG": {"name": "Hoa Phat", "score": 85.0, "recommendation": "Strong Buy"},
        "VCB": {"name": "Vietcombank", "score": 88.0, "recommendation": "Strong Buy"},
    }
    
    print("\n" + "="*80)
    print("🏆 TOP STOCKS RANKING")
    print("="*80)
    
    # Sort by score
    sorted_stocks = sorted(stocks.items(), key=lambda x: x[1]["score"], reverse=True)
    
    for i, (symbol, data) in enumerate(sorted_stocks, 1):
        print(f"{i}. {symbol} - {data['name']:20} | Score: {data['score']}/100 | {data['recommendation']}")
    
    print("="*80)


if __name__ == "__main__":
    print("🚀 DEMO HỆ THỐNG PHÂN TÍCH CHỨNG KHOÁN\n")
    
    # Run example
    example_vnm_analysis()
    
    # Compare multiple stocks
    example_multiple_stocks()
    
    print("\n✅ Demo completed!")
    print("📚 Xem MODEL_DOCUMENTATION.md để biết thêm chi tiết về các models")
