from pydantic import BaseModel
from typing import Optional, List
from datetime import date

class SocialTrend(BaseModel):
    """Xu hướng xã hội & văn hóa - Ảnh hưởng hành vi tiêu dùng và nhu cầu"""
    trend_date: date
    trend_type: str                     # "Demographic", "Consumer", "Technology", "Cultural", "Environmental"
    title: str
    description: Optional[str] = None
    
    # Phân loại
    trend_stage: Optional[str] = None   # "Emerging", "Growing", "Mature", "Declining"
    impact_horizon: Optional[str] = None  # "Short-term", "Medium-term", "Long-term"
    affected_sectors: Optional[List[str]] = None
    
    # Đánh giá
    adoption_rate: Optional[float] = None    # Tỷ lệ chấp nhận (%)
    market_size_impact: Optional[str] = None # "Expanding", "Contracting", "Neutral"


class DemographicData(BaseModel):
    """Dữ liệu nhân khẩu học - Cơ cấu dân số ảnh hưởng nhu cầu"""
    report_date: date
    country: str = "Vietnam"
    
    # Dân số cơ bản
    total_population: Optional[float] = None        # Tổng dân số (triệu người)
    population_growth_rate: Optional[float] = None  # Tỷ lệ tăng dân số (%)
    median_age: Optional[float] = None              # Tuổi trung vị
    
    # Cơ cấu tuổi
    age_0_14_percent: Optional[float] = None        # Dưới 15 tuổi (%)
    age_15_64_percent: Optional[float] = None       # 15-64 tuổi (%)
    age_65_plus_percent: Optional[float] = None     # Trên 65 tuổi (%)
    
    # Thu nhập & Tầng lớp
    middle_class_percent: Optional[float] = None    # Tầng lớp trung lưu (%)
    average_income: Optional[float] = None          # Thu nhập bình quân (triệu VND/năm)
    gini_coefficient: Optional[float] = None        # Hệ số Gini (bất bình đẳng)
    
    # Đô thị hóa
    urbanization_rate: Optional[float] = None       # Tỷ lệ đô thị hóa (%)
    urban_population: Optional[float] = None        # Dân số thành thị (triệu)
    
    # Tác động
    sectors_impacted: Optional[List[str]] = None    # Ngành bị ảnh hưởng


class ConsumerBehavior(BaseModel):
    """Hành vi tiêu dùng - Thay đổi trong chi tiêu và sở thích"""
    report_date: date
    behavior_type: str                  # "Spending", "Shopping", "Payment", "Preference"
    description: str
    
    # Chi tiêu
    consumer_spending_growth: Optional[float] = None  # Tăng trưởng chi tiêu (%)
    savings_rate: Optional[float] = None              # Tỷ lệ tiết kiệm (%)
    
    # Kênh mua sắm
    online_shopping_rate: Optional[float] = None      # Tỷ lệ mua online (%)
    mobile_commerce_rate: Optional[float] = None      # Mua qua mobile (%)
    
    # Ưu tiên tiêu dùng
    top_spending_categories: Optional[List[str]] = None  # Top ngành được chi tiêu
    eco_conscious_rate: Optional[float] = None        # Ý thức môi trường (%)
    health_conscious_rate: Optional[float] = None     # Ý thức sức khỏe (%)
    
    # Phương thức thanh toán
    digital_payment_adoption: Optional[float] = None  # Thanh toán số (%)
    cash_usage_rate: Optional[float] = None           # Sử dụng tiền mặt (%)
    
    affected_sectors: Optional[List[str]] = None


class TechnologyAdoption(BaseModel):
    """Chấp nhận công nghệ mới - Chuyển đổi số và đổi mới"""
    report_date: date
    technology: str                     # "AI", "5G", "IoT", "Blockchain", "Cloud", "EV"
    description: Optional[str] = None
    
    # Mức độ chấp nhận
    adoption_rate: Optional[float] = None           # Tỷ lệ chấp nhận (%)
    user_base: Optional[int] = None                 # Số người dùng
    market_penetration: Optional[float] = None      # Thâm nhập thị trường (%)
    
    # Tăng trưởng
    growth_rate_yoy: Optional[float] = None         # Tăng trưởng YoY (%)
    projected_market_size: Optional[float] = None   # Quy mô thị trường dự kiến (tỷ USD)
    
    # Tác động
    disrupted_industries: Optional[List[str]] = None    # Ngành bị đột phá
    beneficiary_sectors: Optional[List[str]] = None     # Ngành hưởng lợi
    investment_trend: Optional[str] = None              # "Increasing", "Stable", "Decreasing"


class EnvironmentalTrend(BaseModel):
    """Xu hướng môi trường - ESG và phát triển bền vững"""
    report_date: date
    trend_type: str                     # "Climate", "Renewable", "Circular Economy", "Carbon Neutral"
    title: str
    description: Optional[str] = None
    
    # Chỉ số môi trường
    carbon_emission_target: Optional[float] = None  # Mục tiêu giảm CO2 (%)
    renewable_energy_percent: Optional[float] = None # Tỷ lệ năng lượng tái tạo (%)
    
    # Áp lực quy định
    esg_compliance_pressure: Optional[str] = None   # "High", "Medium", "Low"
    carbon_tax_likelihood: Optional[str] = None     # Khả năng thuế carbon
    
    # Cơ hội & Thách thức
    green_investment_trend: Optional[str] = None    # Xu hướng đầu tư xanh
    transition_cost: Optional[str] = None           # Chi phí chuyển đổi
    affected_sectors: Optional[List[str]] = None


class CulturalEvent(BaseModel):
    """Sự kiện văn hóa - Lễ hội, sự kiện lớn ảnh hưởng tiêu dùng"""
    event_date: date
    event_name: str                     # "Tết", "Black Friday", "World Cup", etc.
    event_type: str                     # "Holiday", "Festival", "Sporting", "Entertainment"
    
    # Tác động tiêu dùng
    spending_boost_sectors: Optional[List[str]] = None  # Ngành tăng tiêu dùng
    estimated_spending_increase: Optional[float] = None # Tăng chi tiêu dự kiến (%)
    duration_days: Optional[int] = None                 # Thời gian ảnh hưởng (ngày)
