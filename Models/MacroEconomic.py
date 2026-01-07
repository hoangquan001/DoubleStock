from pydantic import BaseModel
from typing import Optional
from datetime import date

class MacroEconomicData(BaseModel):
    """Dữ liệu kinh tế vĩ mô - Ảnh hưởng toàn bộ thị trường"""
    country: str = "Vietnam"            # Quốc gia
    report_date: date
    period: str                         # "Q1", "Q2", "Q3", "Q4", "Monthly"
    
    # Chỉ số tăng trưởng kinh tế
    gdp: Optional[float] = None                 # GDP (tỷ USD)
    gdp_growth_rate: Optional[float] = None     # Tốc độ tăng trưởng GDP (%)
    gdp_per_capita: Optional[float] = None      # GDP bình quân đầu người (USD)
    
    # Lạm phát & Giá cả
    cpi: Optional[float] = None                 # Chỉ số giá tiêu dùng
    inflation_rate: Optional[float] = None      # Tỷ lệ lạm phát (%)
    core_inflation: Optional[float] = None      # Lạm phát cơ bản (%)
    ppi: Optional[float] = None                 # Chỉ số giá sản xuất
    
    # Chính sách tiền tệ
    interest_rate: Optional[float] = None       # Lãi suất điều hành của NHNN (%)
    discount_rate: Optional[float] = None       # Lãi suất tái chiết khấu (%)
    refinancing_rate: Optional[float] = None    # Lãi suất tái cấp vốn (%)
    interbank_rate: Optional[float] = None      # Lãi suất liên ngân hàng (%)
    
    # Tỷ giá & Ngoại hối
    exchange_rate_usd: Optional[float] = None   # Tỷ giá VND/USD
    exchange_rate_change: Optional[float] = None # Biến động tỷ giá (%)
    foreign_reserves: Optional[float] = None    # Dự trữ ngoại hối (tỷ USD)
    
    # Đầu tư & Thương mại
    fdi_inflow: Optional[float] = None          # Vốn FDI đăng ký (tỷ USD)
    fdi_disbursed: Optional[float] = None       # Vốn FDI giải ngân (tỷ USD)
    export_value: Optional[float] = None        # Kim ngạch xuất khẩu (tỷ USD)
    import_value: Optional[float] = None        # Kim ngạch nhập khẩu (tỷ USD)
    trade_balance: Optional[float] = None       # Cán cân thương mại (tỷ USD)
    
    # Sản xuất & Kinh doanh
    pmi_manufacturing: Optional[float] = None   # Chỉ số PMI sản xuất
    pmi_services: Optional[float] = None        # Chỉ số PMI dịch vụ
    industrial_production: Optional[float] = None # Chỉ số sản xuất công nghiệp
    capacity_utilization: Optional[float] = None  # Tỷ lệ sử dụng công suất (%)
    
    # Lao động
    unemployment_rate: Optional[float] = None   # Tỷ lệ thất nghiệp (%)
    labor_force: Optional[float] = None         # Lực lượng lao động (triệu người)
    average_wage: Optional[float] = None        # Lương trung bình (triệu VND/tháng)
    
    # Tín dụng & Thanh khoản
    credit_growth: Optional[float] = None       # Tăng trưởng tín dụng (%)
    m2_money_supply: Optional[float] = None     # Cung tiền M2 (nghìn tỷ VND)
    m2_growth_rate: Optional[float] = None      # Tăng trưởng M2 (%)
    
    # Chỉ số thị trường chứng khoán
    vn_index: Optional[float] = None            # Chỉ số VN-Index
    vn_index_change: Optional[float] = None     # Thay đổi VN-Index (%)
    market_cap_to_gdp: Optional[float] = None   # Tỷ lệ vốn hóa/GDP (%)
    
    # Tài chính công
    government_debt: Optional[float] = None     # Nợ công (% GDP)
    budget_deficit: Optional[float] = None      # Thặng dư/Thâm hụt ngân sách (% GDP)
    
    # Năng lượng & Hàng hóa
    oil_price_brent: Optional[float] = None     # Giá dầu Brent (USD/thùng)
    gold_price_vn: Optional[float] = None       # Giá vàng SJC (triệu VND/lượng)
    
    # Niềm tin & Tâm lý
    consumer_confidence: Optional[float] = None  # Chỉ số niềm tin người tiêu dùng
    business_confidence: Optional[float] = None  # Chỉ số niềm tin doanh nghiệp
