from pydantic import BaseModel
from typing import Optional, List
from datetime import date

class BusinessProfile(BaseModel):
    """Hồ sơ kinh doanh - Thông tin chi tiết về mô hình kinh doanh"""
    symbol: str
    last_updated: date
    
    # Mô hình kinh doanh
    business_model: Optional[str] = None            # B2B, B2C, B2B2C, Platform, etc.
    revenue_streams: Optional[List[str]] = None     # Các nguồn doanh thu
    value_proposition: Optional[str] = None         # Giá trị cốt lõi
    
    # Sản phẩm & Dịch vụ
    main_products: Optional[List[str]] = None       # Sản phẩm chính
    product_categories: Optional[List[str]] = None  # Danh mục sản phẩm
    new_products_pipeline: Optional[List[str]] = None # Sản phẩm mới đang phát triển
    
    # Thị trường & Khách hàng
    target_market: Optional[str] = None             # Thị trường mục tiêu
    customer_segments: Optional[List[str]] = None   # Phân khúc khách hàng
    geographic_presence: Optional[List[str]] = None # Khu vực hoạt động
    customer_concentration: Optional[str] = None    # "High", "Medium", "Low"
    
    # Chuỗi cung ứng
    key_suppliers: Optional[List[str]] = None       # Nhà cung cấp chính
    supplier_concentration: Optional[str] = None    # Mức độ phụ thuộc vào NCC
    supply_chain_risk: Optional[str] = None         # "High", "Medium", "Low"
    
    # Đối tác chiến lược
    strategic_partners: Optional[List[str]] = None  # Đối tác quan trọng
    distribution_channels: Optional[List[str]] = None # Kênh phân phối
    
    # Năng lực cạnh tranh
    competitive_advantages: Optional[List[str]] = None  # Lợi thế cạnh tranh
    core_competencies: Optional[List[str]] = None   # Năng lực cốt lõi
    unique_selling_points: Optional[List[str]] = None # Điểm khác biệt
    
    # Technology & Innovation
    technology_stack: Optional[List[str]] = None    # Công nghệ sử dụng
    rd_focus: Optional[List[str]] = None            # Trọng tâm R&D
    digital_transformation_status: Optional[str] = None # "Leading", "Progressing", "Lagging"
    
    # Nhân sự
    key_management: Optional[List[str]] = None      # Ban lãnh đạo chính
    management_experience: Optional[str] = None     # Kinh nghiệm quản lý
    employee_satisfaction: Optional[str] = None     # "High", "Medium", "Low"
    talent_retention: Optional[str] = None          # Khả năng giữ chân nhân tài


class CompetitiveAnalysis(BaseModel):
    """Phân tích cạnh tranh - So sánh với đối thủ"""
    symbol: str
    analysis_date: date
    
    # Đối thủ cạnh tranh
    main_competitors: List[str]                     # Đối thủ chính (mã CK)
    
    # Vị thế thị trường
    market_position: str                            # "Leader", "Challenger", "Follower", "Niche"
    market_share: Optional[float] = None            # Thị phần (%)
    market_share_trend: Optional[str] = None        # "Growing", "Stable", "Declining"
    
    # So sánh năng lực
    product_quality_vs_competitors: Optional[str] = None    # "Superior", "Comparable", "Inferior"
    pricing_vs_competitors: Optional[str] = None            # "Premium", "Competitive", "Discount"
    brand_strength_vs_competitors: Optional[str] = None     # "Stronger", "Similar", "Weaker"
    
    # Barriers to entry
    barriers_to_entry: Optional[str] = None         # "High", "Medium", "Low"
    threat_of_new_entrants: Optional[str] = None    # "High", "Medium", "Low"
    
    # Competitive intensity
    competitive_intensity: Optional[str] = None     # "Very High", "High", "Medium", "Low"
    price_competition: Optional[str] = None         # "Intense", "Moderate", "Mild"


class SWOT(BaseModel):
    """Phân tích SWOT - Strengths, Weaknesses, Opportunities, Threats"""
    symbol: str
    analysis_date: date
    
    # Điểm mạnh
    strengths: List[str]                            # Điểm mạnh nội tại
    
    # Điểm yếu
    weaknesses: List[str]                           # Điểm yếu cần khắc phục
    
    # Cơ hội
    opportunities: List[str]                        # Cơ hội từ bên ngoài
    
    # Thách thức
    threats: List[str]                              # Rủi ro và thách thức
    
    # Chiến lược đề xuất
    strategic_recommendations: Optional[List[str]] = None


class RiskAssessment(BaseModel):
    """Đánh giá rủi ro - Các rủi ro kinh doanh"""
    symbol: str
    assessment_date: date
    
    # Rủi ro tài chính
    financial_risk: Optional[str] = None            # "High", "Medium", "Low"
    liquidity_risk: Optional[str] = None            # Rủi ro thanh khoản
    debt_risk: Optional[str] = None                 # Rủi ro nợ
    
    # Rủi ro hoạt động
    operational_risk: Optional[str] = None          # Rủi ro vận hành
    supply_chain_risk: Optional[str] = None         # Rủi ro chuỗi cung ứng
    production_risk: Optional[str] = None           # Rủi ro sản xuất
    
    # Rủi ro thị trường
    market_risk: Optional[str] = None               # Rủi ro thị trường
    competition_risk: Optional[str] = None          # Rủi ro cạnh tranh
    demand_risk: Optional[str] = None               # Rủi ro nhu cầu
    
    # Rủi ro quy định
    regulatory_risk: Optional[str] = None           # Rủi ro pháp lý
    compliance_risk: Optional[str] = None           # Rủi ro tuân thủ
    
    # Rủi ro khác
    technology_risk: Optional[str] = None           # Rủi ro công nghệ
    cyber_security_risk: Optional[str] = None       # Rủi ro an ninh mạng
    environmental_risk: Optional[str] = None        # Rủi ro môi trường
    reputational_risk: Optional[str] = None         # Rủi ro danh tiếng
    
    # Tổng quan rủi ro
    overall_risk_rating: Optional[str] = None       # "Very High", "High", "Medium", "Low", "Very Low"
    risk_mitigation_measures: Optional[List[str]] = None # Biện pháp giảm thiểu


class ESGScore(BaseModel):
    """Điểm ESG - Environmental, Social, Governance"""
    symbol: str
    report_date: date
    
    # Environmental (Môi trường)
    environmental_score: Optional[float] = None     # 0-100
    carbon_footprint: Optional[str] = None          # Dấu chân carbon
    renewable_energy_use: Optional[float] = None    # % năng lượng tái tạo
    waste_management: Optional[str] = None          # Quản lý chất thải
    
    # Social (Xã hội)
    social_score: Optional[float] = None            # 0-100
    employee_welfare: Optional[str] = None          # Phúc lợi nhân viên
    diversity_inclusion: Optional[str] = None       # Đa dạng và hòa nhập
    community_engagement: Optional[str] = None      # Đóng góp cộng đồng
    
    # Governance (Quản trị)
    governance_score: Optional[float] = None        # 0-100
    board_independence: Optional[float] = None      # % thành viên HĐQT độc lập
    transparency: Optional[str] = None              # Minh bạch thông tin
    shareholder_rights: Optional[str] = None        # Quyền cổ đông
    
    # Tổng điểm
    total_esg_score: Optional[float] = None         # 0-100
    esg_rating: Optional[str] = None                # "AAA", "AA", "A", "BBB", "BB", "B", "CCC"
    esg_risk_level: Optional[str] = None            # "Negligible", "Low", "Medium", "High", "Severe"
