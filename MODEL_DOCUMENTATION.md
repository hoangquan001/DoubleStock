# HỆ THỐNG MODEL PHÂN TÍCH CHỨNG KHOÁN BẰNG AI

## Tổng quan
Hệ thống bao gồm **10 nhóm model chính** với hơn **40+ data models** chi tiết, phân tích toàn diện các yếu tố ảnh hưởng đến thị trường chứng khoán từ nhiều khía cạnh: Tài chính, Kinh tế, Chính trị, Xã hội, Văn hóa, Công nghệ, và Tâm lý thị trường.

---

## 📊 NHÓM 1: THÔNG TIN CÔNG TY & KINH DOANH

### **CompanyInfo** - Thông tin doanh nghiệp cơ bản
- Tên công ty, mã CK, ngành nghề, sàn giao dịch
- Trụ sở, website, CEO, số nhân viên
- Ngày thành lập, ngày niêm yết

### **BusinessProfile** - Hồ sơ kinh doanh chi tiết
- Mô hình kinh doanh (B2B, B2C, Platform...)
- Sản phẩm/dịch vụ chính
- Thị trường mục tiêu, phân khúc khách hàng
- Nhà cung cấp, đối tác chiến lược
- Lợi thế cạnh tranh, năng lực cốt lõi
- Công nghệ, R&D, chuyển đổi số
- Ban lãnh đạo, quản trị nhân sự

### **CompetitiveAnalysis** - Phân tích cạnh tranh
- Đối thủ cạnh tranh chính
- Vị thế thị trường, thị phần
- So sánh chất lượng, giá cả, thương hiệu
- Rào cản gia nhập, cường độ cạnh tranh

### **SWOT** - Điểm mạnh, yếu, cơ hội, thách thức
- Strengths (Điểm mạnh nội tại)
- Weaknesses (Điểm yếu)
- Opportunities (Cơ hội bên ngoài)
- Threats (Rủi ro và thách thức)

### **RiskAssessment** - Đánh giá rủi ro
- Rủi ro tài chính (thanh khoản, nợ)
- Rủi ro hoạt động (vận hành, sản xuất)
- Rủi ro thị trường (cạnh tranh, nhu cầu)
- Rủi ro quy định (pháp lý, tuân thủ)
- Rủi ro công nghệ, an ninh mạng, môi trường

### **ESGScore** - Điểm ESG
- Environmental (Môi trường): Carbon footprint, năng lượng tái tạo
- Social (Xã hội): Phúc lợi nhân viên, đa dạng, cộng đồng
- Governance (Quản trị): Độc lập HĐQT, minh bạch, quyền cổ đông

---

## 💰 NHÓM 2: DỮ LIỆU TÀI CHÍNH

### **FinancialReport** - Báo cáo tài chính
**Kết quả kinh doanh:**
- Doanh thu, lợi nhuận (gộp, hoạt động, sau thuế)
- EBITDA

**Bảng cân đối kế toán:**
- Tài sản (ngắn hạn, dài hạn, tổng)
- Nợ phải trả (ngắn hạn, dài hạn, tổng)
- Vốn chủ sở hữu

**Lưu chuyển tiền tệ:**
- Dòng tiền hoạt động, đầu tư, tài chính
- Dòng tiền tự do (Free Cash Flow)

**Chỉ số tài chính quan trọng:**
- EPS, ROE, ROA, ROIC
- Biên lợi nhuận (gộp, hoạt động, ròng)
- Tỷ số thanh khoản (Current Ratio, Quick Ratio)
- Tỷ số nợ (Debt/Equity, Debt/Assets)
- Khả năng thanh toán lãi vay

**Chỉ số định giá:**
- P/E, P/B, P/S

**Tăng trưởng YoY:**
- Doanh thu, lợi nhuận, EPS

---

## 📈 NHÓM 3: DỮ LIỆU THỊ TRƯỜNG & GIAO DỊCH

### **MarketData** - Dữ liệu giá và khối lượng
- Giá (open, high, low, close, adjusted)
- Khối lượng, giá trị giao dịch
- Giá tham chiếu, trần, sàn
- Thanh khoản

**Chỉ số kỹ thuật:**
- Moving Averages (SMA, EMA)
- RSI, MACD, Bollinger Bands
- Volatility, ATR
- Market cap, shares outstanding

### **ForeignTrading** - Giao dịch nhà đầu tư nước ngoài
- Khối lượng mua/bán
- Giá trị ròng (net value)

### **ProprietaryTrading** - Giao dịch tự doanh
- Giá trị mua/bán
- Net value

---

## 👥 NHÓM 4: CƠ CẤU SỞ HỮU & SỰ KIỆN

### **ShareholderStructure** - Cơ cấu cổ đông
- Cổ đông lớn (tên, loại, % sở hữu)
- Tổng số cổ phiếu
- Room nước ngoài, sở hữu nước ngoài hiện tại

### **CorporateEvent** - Sự kiện công ty
- Loại sự kiện (cổ tức, phát hành, M&A, thay đổi nhân sự)
- Đánh giá tác động

---

## 🏭 NHÓM 5: PHÂN TÍCH NGÀNH

### **SectorData** - Dữ liệu ngành
- Chỉ số ngành
- P/E, P/B, ROE trung bình ngành
- Tăng trưởng doanh thu/lợi nhuận ngành
- Quy mô thị trường, vốn hóa
- Số công ty, độ tập trung thị trường
- Xu hướng, sentiment đầu tư
- Cơ hội và rủi ro chính

### **IndustryComparison** - So sánh với ngành
- So sánh định giá (P/E, P/B percentile)
- So sánh hiệu quả (ROE, profit margin)
- So sánh tăng trưởng
- Vị thế cạnh tranh, thị phần

### **SectorCycle** - Chu kỳ ngành
- Giai đoạn chu kỳ kinh tế
- Hiệu suất điển hình, độ biến động
- Nhạy cảm với lãi suất, kinh tế

---

## 🧠 NHÓM 6: TÂM LÝ THỊ TRƯỜNG (SENTIMENT)

### **SentimentData** - Tâm lý tổng hợp
- Overall sentiment score (-1 to 1)
- Sentiment từ news, social media, analyst
- Số lượng mention (positive, negative, neutral)
- Xu hướng sentiment

### **NewsAnalysis** - Phân tích tin tức
- Tiêu đề, nguồn, tóm tắt
- Sentiment score
- Phân loại (Earnings, M&A, Product, Scandal)
- Keywords, topics
- Engagement (views, shares, comments)

### **SocialMediaSentiment** - Mạng xã hội
- Platform (Facebook, Twitter, Reddit, StockTwits)
- Sentiment score, % bullish/bearish
- Số bài đăng, tương tác, reach
- Trending keywords, hashtags

### **AnalystRating** - Đánh giá nhà phân tích
- Công ty phân tích, tên analyst
- Khuyến nghị (Strong Buy → Strong Sell)
- Target price, upside potential
- Dự báo EPS, doanh thu
- Điểm nổi bật, rủi ro

### **AnalystConsensus** - Consensus
- Số lượng analyst
- Phân bố khuyến nghị (Buy/Hold/Sell)
- Target price trung bình, cao, thấp
- Consensus EPS

### **InvestorConfidence** - Niềm tin nhà đầu tư
- Fear & Greed Index
- Put/Call ratio
- Dòng vốn (retail, institutional, foreign)
- Nợ margin
- Market sentiment, volatility index

---

## 🌍 NHÓM 7: KINH TẾ VĨ MÔ

### **MacroEconomicData** - Dữ liệu vĩ mô
**Tăng trưởng:**
- GDP, GDP growth rate, GDP per capita

**Lạm phát:**
- CPI, inflation rate, PPI

**Chính sách tiền tệ:**
- Lãi suất điều hành, tái chiết khấu, interbank

**Tỷ giá & Ngoại hối:**
- USD/VND, dự trữ ngoại hối

**Đầu tư & Thương mại:**
- FDI, xuất/nhập khẩu, cán cân thương mại

**Sản xuất:**
- PMI (manufacturing, services)
- Industrial production, capacity utilization

**Lao động:**
- Tỷ lệ thất nghiệp, lương trung bình

**Tín dụng:**
- Tăng trưởng tín dụng, M2, M2 growth

**Chứng khoán:**
- VN-Index, Market cap/GDP ratio

**Tài chính công:**
- Nợ công, thâm hụt ngân sách

**Hàng hóa:**
- Giá dầu, vàng

**Niềm tin:**
- Consumer confidence, business confidence

---

## 🏛️ NHÓM 8: YẾU TỐ CHÍNH TRỊ

### **PoliticalEvent** - Sự kiện chính trị
- Loại (Policy, Law, Regulation, Trade, Geopolitical, Election)
- Mức độ tác động, phạm vi
- Ngành/công ty bị ảnh hưởng
- Sentiment

### **TaxPolicy** - Chính sách thuế
- Thuế TNDN, VAT, nhập/xuất khẩu
- Ngành bị ảnh hưởng

### **RegulatoryChange** - Thay đổi quy định
- Loại (Banking, Securities, Real Estate, etc.)
- Room nước ngoài mới
- Yêu cầu cấp phép, chi phí tuân thủ

### **TradeAgreement** - Hiệp định thương mại
- Tên hiệp định (EVFTA, CPTPP, RCEP)
- Các nước tham gia
- Giảm thuế, mở rộng thị trường
- Ngành hưởng lợi

### **GeopoliticalEvent** - Địa chính trị
- Xung đột, căng thẳng, liên minh, trừng phạt
- Tác động chuỗi cung ứng
- Ảnh hưởng hàng hóa (Oil, Gas, Metal)

---

## 👨‍👩‍👧‍👦 NHÓM 9: XU HƯỚNG XÃ HỘI & VĂN HÓA

### **SocialTrend** - Xu hướng xã hội
- Loại (Demographic, Consumer, Technology, Cultural, Environmental)
- Giai đoạn (Emerging, Growing, Mature, Declining)
- Tỷ lệ chấp nhận
- Ngành bị ảnh hưởng

### **DemographicData** - Nhân khẩu học
- Tổng dân số, tốc độ tăng, tuổi trung vị
- Cơ cấu tuổi
- Tầng lớp trung lưu, thu nhập bình quân
- Đô thị hóa

### **ConsumerBehavior** - Hành vi tiêu dùng
- Tăng trưởng chi tiêu, tỷ lệ tiết kiệm
- Mua sắm online, mobile commerce
- Ưu tiên tiêu dùng (ngành nào được chi nhiều)
- Ý thức môi trường, sức khỏe
- Thanh toán số

### **TechnologyAdoption** - Chấp nhận công nghệ
- Công nghệ (AI, 5G, IoT, Blockchain, Cloud, EV)
- Tỷ lệ chấp nhận, số người dùng
- Tăng trưởng, quy mô thị trường dự kiến
- Ngành bị đột phá, ngành hưởng lợi

### **EnvironmentalTrend** - Xu hướng môi trường
- Loại (Climate, Renewable, Circular Economy, Carbon Neutral)
- Mục tiêu giảm CO2, % năng lượng tái tạo
- Áp lực ESG, khả năng thuế carbon
- Đầu tư xanh, chi phí chuyển đổi

### **CulturalEvent** - Sự kiện văn hóa
- Lễ hội (Tết, Black Friday, World Cup)
- Ngành tăng tiêu dùng
- Dự kiến tăng chi tiêu

---

## 🤖 NHÓM 10: DỰ ĐOÁN & PHÂN TÍCH AI

### **AIPrediction** - Dự đoán AI
**Dự đoán giá:**
- Giá dự đoán 1, 7, 30, 90 ngày

**Xu hướng:**
- Trend prediction (Uptrend, Downtrend, Sideways)
- Confidence level

**Khuyến nghị:**
- Strong Buy → Strong Sell
- Recommendation score

**Điểm số:**
- Technical, fundamental, sentiment, overall score

**Xác suất:**
- % tăng/giảm/đi ngang

**Support & Resistance:**
- Các mức hỗ trợ, kháng cự

**Trading:**
- Entry price, stop loss, take profit
- Risk level

**Yếu tố:**
- Key factors, positive/negative signals
- Feature importance (AI explainability)

### **StockScore** - Điểm tổng hợp
**Tổng điểm:** 0-100, Rating (Excellent → Poor)

**Điểm chi tiết:**
1. **Financial Score:** Profitability, growth, liquidity, debt
2. **Valuation Score:** P/E, P/B, relative valuation
3. **Technical Score:** Trend, momentum, volume
4. **Sentiment Score:** News, analyst, social sentiment
5. **Macro Score:** Sector performance, economic conditions
6. **Business Score:** Management, competitive position, ESG

**Phân loại:**
- Risk-return profile
- Investment style (Growth, Value, Dividend)
- Suitable for (Long-term, Day trader, etc.)

**So sánh:**
- Percentile trong ngành, thị trường
- Thay đổi điểm theo thời gian

### **TradingSignal** - Tín hiệu giao dịch
- Loại tín hiệu (Buy, Sell, Hold)
- Độ mạnh (Strong, Moderate, Weak)
- Current price, target price, stop loss
- Expected return, holding period
- Lý do (technical, fundamental)
- Position size, risk/reward ratio

### **AIModelPerformance** - Hiệu suất model
- Accuracy (price, trend, recommendation)
- MAE, RMSE
- Average return, Sharpe ratio, win rate
- Confidence calibration
- Weak/strong areas

---

## 🎯 CÁCH SỬ DỤNG HỆ THỐNG

### **Bước 1: Thu thập dữ liệu**
Collect data từ nhiều nguồn:
- API tài chính (VNDirect, SSI, Bloomberg)
- Web scraping (tin tức, mạng xã hội)
- Government data (GSO, NHNN)
- International sources (IMF, World Bank)

### **Bước 2: Chuẩn hóa dữ liệu**
Parse và validate theo Pydantic models

### **Bước 3: Feature Engineering**
Tạo features cho AI từ tất cả data models:
- Technical indicators từ MarketData
- Financial ratios từ FinancialReport
- Sentiment scores từ SentimentData
- Macro indicators từ MacroEconomicData
- Risk factors từ các models khác

### **Bước 4: AI Training**
Train models với:
- **Supervised Learning:** Dự đoán giá, trend
- **NLP:** Sentiment analysis từ news/social
- **Time Series:** LSTM, Transformer cho dự đoán
- **Ensemble Methods:** Kết hợp nhiều models

### **Bước 5: Scoring & Recommendation**
- Tính StockScore tổng hợp
- Generate AIPrediction
- Create TradingSignals

### **Bước 6: Monitoring & Feedback**
- Track AIModelPerformance
- Continuously improve models
- A/B testing strategies

---

## 📦 CẤU TRÚC DỮ LIỆU CHO AI

```python
# Input cho AI Model
features = {
    # Technical (30+ features)
    "price_data": [...],
    "volume_data": [...],
    "technical_indicators": [...],
    
    # Fundamental (40+ features)
    "financial_ratios": [...],
    "growth_metrics": [...],
    "valuation_metrics": [...],
    
    # Sentiment (20+ features)
    "news_sentiment": [...],
    "social_sentiment": [...],
    "analyst_ratings": [...],
    
    # Macro (30+ features)
    "gdp_growth": [...],
    "interest_rates": [...],
    "inflation": [...],
    
    # Sector (15+ features)
    "sector_performance": [...],
    "relative_strength": [...],
    
    # Business (20+ features)
    "competitive_position": [...],
    "esg_scores": [...],
    
    # Political/Social (10+ features)
    "policy_impact": [...],
    "demographic_trends": [...],
}

# Output từ AI Model
prediction = {
    "price_predictions": [...],
    "trend": "...",
    "recommendation": "...",
    "confidence": 0.85,
    "risk_level": "...",
    "stock_score": 78.5,
}
```

---

## 🚀 TÍNH NĂNG NỔI BẬT

### ✅ **Toàn diện**
- Cover tất cả yếu tố ảnh hưởng thị trường
- Từ micro (công ty) đến macro (kinh tế toàn cầu)

### ✅ **Đa chiều**
- Tài chính, Kỹ thuật, Tâm lý, Vĩ mô, Chính trị, Xã hội

### ✅ **AI-Ready**
- Structured data cho machine learning
- Feature-rich cho training
- Explainable AI với feature importance

### ✅ **Scalable**
- Pydantic validation
- Type hints
- Easy integration

### ✅ **Actionable**
- TradingSignals cụ thể
- StockScore dễ hiểu
- Risk management built-in

---

## 📚 KẾT LUẬN

Hệ thống model này cung cấp framework hoàn chỉnh để:
1. **Collect** dữ liệu toàn diện
2. **Analyze** từ nhiều góc độ
3. **Predict** bằng AI
4. **Score** và ranking cổ phiếu
5. **Generate** tín hiệu giao dịch
6. **Manage** rủi ro

Với **40+ models** và **200+ fields**, AI có đủ thông tin để đưa ra quyết định đầu tư thông minh dựa trên phân tích toàn diện, không chỉ dựa vào giá và khối lượng đơn thuần.
