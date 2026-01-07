# 📊 Hệ Thống Phân Tích Chứng Khoán Bằng AI

Hệ thống data models toàn diện cho phân tích và dự đoán thị trường chứng khoán sử dụng AI, bao gồm tất cả các yếu tố ảnh hưởng từ tài chính, kinh tế, chính trị, xã hội, văn hóa đến tâm lý thị trường.

## 🎯 Tính Năng

- ✅ **70+ Data Models** phân tích đa chiều
- ✅ **14 Nhóm Dữ Liệu** chính:
  - 💼 Thông tin công ty & Kinh doanh
  - 💰 Dữ liệu tài chính
  - 📈 Dữ liệu thị trường & Giao dịch
  - 👥 Cơ cấu sở hữu & Sự kiện
  - 🏭 Phân tích ngành
  - 🧠 Tâm lý thị trường (Sentiment)
  - 🌍 Kinh tế vĩ mô
  - 🏛️ Yếu tố chính trị
  - 👨‍👩‍👧‍👦 Xu hướng xã hội & Văn hóa
  - 🤖 Dự đoán & Phân tích AI
  - 📊 Advanced Trading (Insider, Institutional, Supply Chain)
  - 🎯 Advanced Analytics (Anomaly, Manipulation, Smart Money)
  - 🔬 Deep Analysis (Regime, Quality, Cycle, Moat)
  - 🔗 Relationships & Cross-references

## 📦 Cài Đặt

```bash
pip install pydantic
```

## 🚀 Sử Dụng

### Import Models

```python
from Models import (
    CompanyInfo,
    FinancialReport,
    MarketData,
    SentimentData,
    MacroEconomicData,
    AIPrediction,
    StockScore
)

# Hoặc import tất cả
from FullStockData import StockFullData
```

### Tạo Dữ Liệu

```python
from datetime import date
from Models import CompanyInfo, FinancialReport, StockScore

# Thông tin công ty
company = CompanyInfo(
    symbol="VNM",
    company_name="Vinamilk",
    industry="Food & Beverage",
    exchange="HOSE"
)

# Báo cáo tài chính
financial = FinancialReport(
    symbol="VNM",
    report_date=date(2024, 12, 31),
    period="Q4",
    year=2024,
    revenue=65000,
    net_profit=12000,
    eps=4500,
    roe=25.5
)

# Điểm đánh giá
score = StockScore(
    symbol="VNM",
    score_date=date.today(),
    total_score=85.5,
    rating="Excellent",
    financial_score=88.0,
    valuation_score=82.0,
    technical_score=85.0,
    sentiment_score=87.0
)
```

### Sử Dụng với AI

```python
# Chuẩn bị features cho AI
def prepare_features(stock_data: StockFullData):
    features = {
        # Technical features
        "sma_20": stock_data.market_data[-1].sma_20,
        "rsi_14": stock_data.market_data[-1].rsi_14,
        
        # Fundamental features
        "roe": stock_data.financial_reports[-1].roe,
        "pe_ratio": stock_data.financial_reports[-1].pe_ratio,
        
        # Sentiment features
        "sentiment_score": stock_data.sentiment_data.sentiment_score,
        
        # Macro features
        "gdp_growth": stock_data.macro_data.gdp_growth_rate,
        "interest_rate": stock_data.macro_data.interest_rate,
    }
    return features

# Train model
from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor()
features = prepare_features(stock_data)
# ... training code
```

### Tạo Dự Đoán

```python
from Models import AIPrediction, TradingSignal

# Dự đoán AI
prediction = AIPrediction(
    symbol="VNM",
    prediction_date=datetime.now(),
    model_version="v1.0",
    predicted_price_7d=82000,
    predicted_price_30d=85000,
    trend_prediction="Uptrend",
    trend_confidence=0.85,
    recommendation="Buy",
    confidence_level=0.82,
    technical_score=85,
    fundamental_score=88,
    sentiment_score=82
)

# Tín hiệu giao dịch
signal = TradingSignal(
    symbol="VNM",
    signal_date=datetime.now(),
    signal_type="Buy",
    signal_strength="Strong",
    current_price=78000,
    target_price=85000,
    stop_loss=75000,
    expected_return=8.97,
    signal_reasons=[
        "Strong fundamental with ROE > 25%",
        "Positive sentiment trend",
        "RSI oversold reversal"
    ]
)
```

## 📊 Các Models Chính

### 1. CompanyInfo & BusinessProfile
Thông tin cơ bản và hồ sơ kinh doanh chi tiết

### 2. FinancialReport
Báo cáo tài chính với 60+ chỉ số quan trọng

### 3. MarketData
Dữ liệu giá, khối lượng, và 15+ chỉ số kỹ thuật

### 4. SentimentData
Phân tích tâm lý từ news, social media, analyst ratings

### 5. MacroEconomicData
50+ chỉ số kinh tế vĩ mô (GDP, lạm phát, lãi suất, FDI...)

### 6. PoliticalEvent
Sự kiện chính trị, chính sách thuế, quy định, thương mại

### 7. SocialTrend
Xu hướng xã hội, nhân khẩu, tiêu dùng, công nghệ

### 8. SectorData
Phân tích ngành, so sánh với competitors

### 9. AIPrediction
Dự đoán giá, xu hướng, khuyến nghị từ AI

### 10. StockScore
Điểm tổng hợp đánh giá toàn diện (0-100)

## 📖 Tài Liệu Chi Tiết

Xem file [MODEL_DOCUMENTATION.md](MODEL_DOCUMENTATION.md) để biết chi tiết về:
- Mô tả đầy đủ từng model
- Tất cả các trường dữ liệu
- Use cases cụ thể
- Best practices
- AI integration guide

## 🏗️ Cấu Trúc Project

```
DoubleStock/
├── Models/
│   ├── __init__.py
│   ├── CompanyInfo.py
│   ├── FinancialReport.py
│   ├── MarketData.py
│   ├── BusinessProfile.py
│   ├── Shareholder.py
│   ├── CorporateEvent.py
│   ├── Trading.py
│   ├── SectorData.py
│   ├── SentimentData.py
│   ├── MacroEconomic.py
│   ├── PoliticalEvent.py
│   ├── SocialTrend.py
│   └── AIPrediction.py
├── FullStockData.py
├── MODEL_DOCUMENTATION.md
└── README.md
```

## 🎓 Ví Dụ Workflow Hoàn Chỉnh

```python
from datetime import date, datetime
from FullStockData import StockFullData
from Models import *

# 1. Thu thập dữ liệu
stock_data = StockFullData(
    symbol="VNM",
    last_updated=date.today(),
    
    # Company info
    company_info=CompanyInfo(...),
    business_profile=BusinessProfile(...),
    
    # Financial
    financial_reports=[FinancialReport(...), ...],
    
    # Market data
    market_data=[MarketData(...), ...],
    
    # Sentiment
    sentiment_data=SentimentData(...),
    news_analysis=[NewsAnalysis(...), ...],
    analyst_ratings=[AnalystRating(...), ...],
    
    # Macro
    macro_data=MacroEconomicData(...),
    
    # Sector
    sector_data=SectorData(...),
    
    # Social trends
    social_trends=[SocialTrend(...), ...],
)

# 2. Feature Engineering
features = extract_features(stock_data)

# 3. AI Prediction
prediction = ai_model.predict(features)

# 4. Generate Score
score = calculate_stock_score(stock_data, prediction)

# 5. Create Trading Signal
signal = generate_trading_signal(stock_data, prediction, score)

# 6. Output
print(f"Stock: {stock_data.symbol}")
print(f"Score: {score.total_score}/100 - {score.rating}")
print(f"Recommendation: {signal.signal_type} - {signal.signal_strength}")
print(f"Target: {signal.target_price}")
```

## 🛠️ Tech Stack

- **Python 3.8+**
- **Pydantic** - Data validation
- **Type Hints** - Code quality
- Ready for:
  - Scikit-learn
  - TensorFlow/PyTorch
  - Pandas/NumPy
  - FastAPI/Django

## 🤝 Contributing

Contributions are welcome! Các model có thể mở rộng với:
- Thêm fields mới
- Thêm sub-models
- Tối ưu hóa structure
- Thêm validation rules

## 📝 License

MIT License

## 📧 Contact

Để hỗ trợ hoặc góp ý, vui lòng mở issue trên GitHub.

---

**Made with ❤️ for Vietnamese Stock Market Analysis**
