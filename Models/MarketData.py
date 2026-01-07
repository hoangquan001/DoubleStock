from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class MarketData(BaseModel):
    """Dữ liệu thị trường - Giá và khối lượng giao dịch"""
    symbol: str
    date: date
    
    # Dữ liệu giá cơ bản
    open_price: float                   # Giá mở cửa
    high_price: float                   # Giá cao nhất
    low_price: float                    # Giá thấp nhất
    close_price: float                  # Giá đóng cửa
    adjusted_close: Optional[float] = None  # Giá điều chỉnh (sau chia tách, cổ tức)
    
    # Khối lượng & giá trị
    volume: int                         # Khối lượng giao dịch
    value: float                        # Giá trị giao dịch (tỷ VND)
    
    # Thông tin phiên giao dịch
    total_deals: Optional[int] = None   # Tổng số lệnh khớp
    average_price: Optional[float] = None  # Giá trung bình
    
    # Chỉ số biến động
    price_change: Optional[float] = None    # Thay đổi giá (VND)
    price_change_percent: Optional[float] = None  # Thay đổi giá (%)
    
    # Giá tham chiếu và trần sàn
    reference_price: Optional[float] = None  # Giá tham chiếu
    ceiling_price: Optional[float] = None    # Giá trần
    floor_price: Optional[float] = None      # Giá sàn
    
    # Thanh khoản
    liquidity_ratio: Optional[float] = None  # Tỷ lệ thanh khoản (volume/total shares)
    turnover_ratio: Optional[float] = None   # Tỷ lệ luân chuyển vốn
    
    # Chỉ số kỹ thuật phổ biến (Technical Indicators)
    sma_20: Optional[float] = None      # Simple Moving Average 20 ngày
    sma_50: Optional[float] = None      # Simple Moving Average 50 ngày
    sma_200: Optional[float] = None     # Simple Moving Average 200 ngày
    ema_12: Optional[float] = None      # Exponential Moving Average 12 ngày
    ema_26: Optional[float] = None      # Exponential Moving Average 26 ngày
    
    rsi_14: Optional[float] = None      # Relative Strength Index 14 ngày
    macd: Optional[float] = None        # MACD line
    macd_signal: Optional[float] = None # MACD signal line
    macd_histogram: Optional[float] = None  # MACD histogram
    
    bollinger_upper: Optional[float] = None  # Bollinger Band trên
    bollinger_middle: Optional[float] = None # Bollinger Band giữa
    bollinger_lower: Optional[float] = None  # Bollinger Band dưới
    
    # Biến động
    volatility_30d: Optional[float] = None   # Độ biến động 30 ngày (%)
    atr_14: Optional[float] = None           # Average True Range 14 ngày
    
    # Market cap & valuation (nếu có)
    market_cap: Optional[float] = None       # Vốn hóa thị trường (tỷ VND)
    shares_outstanding: Optional[int] = None # Số cổ phiếu lưu hành
