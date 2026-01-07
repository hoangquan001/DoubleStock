from pydantic import BaseModel
from typing import Optional, List
from datetime import date

class PoliticalEvent(BaseModel):
    """Sự kiện chính trị - Ảnh hưởng từ chính sách, pháp luật, quan hệ quốc tế"""
    event_date: date
    event_type: str                     # "Policy", "Law", "Regulation", "Trade", "Geopolitical", "Election"
    title: str
    description: Optional[str] = None
    
    # Phân loại tác động
    impact_level: Optional[str] = None  # "High", "Medium", "Low"
    impact_scope: Optional[str] = None  # "National", "Regional", "Global", "Sector-specific"
    affected_sectors: Optional[List[str]] = None  # Các ngành bị ảnh hưởng
    affected_companies: Optional[List[str]] = None  # Các công ty cụ thể (mã CK)
    
    # Đánh giá tác động
    sentiment: Optional[str] = None     # "Positive", "Negative", "Neutral", "Mixed"
    confidence_score: Optional[float] = None  # Độ tin cậy đánh giá (0-1)
    
    # Chi tiết về chính sách
    policy_area: Optional[str] = None   # "Tax", "Trade", "Finance", "Environment", "Labor", "Technology"


class TaxPolicy(BaseModel):
    """Chính sách thuế - Ảnh hưởng trực tiếp đến lợi nhuận doanh nghiệp"""
    effective_date: date
    policy_name: str
    
    corporate_tax_rate: Optional[float] = None      # Thuế TNDN (%)
    vat_rate: Optional[float] = None                # Thuế VAT (%)
    import_tariff: Optional[float] = None           # Thuế nhập khẩu (%)
    export_tax: Optional[float] = None              # Thuế xuất khẩu (%)
    
    affected_sectors: Optional[List[str]] = None
    estimated_impact: Optional[str] = None          # Mô tả tác động


class RegulatoryChange(BaseModel):
    """Thay đổi quy định - Ảnh hưởng hoạt động kinh doanh"""
    effective_date: date
    regulation_type: str                # "Banking", "Securities", "Real Estate", "Energy", "Healthcare", "Technology"
    title: str
    description: Optional[str] = None
    
    # Các quy định cụ thể
    foreign_ownership_limit: Optional[float] = None  # Giới hạn sở hữu nước ngoài mới (%)
    licensing_requirements: Optional[str] = None     # Yêu cầu cấp phép
    compliance_deadline: Optional[date] = None       # Hạn tuân thủ
    
    affected_sectors: Optional[List[str]] = None
    compliance_cost_estimate: Optional[str] = None   # Ước tính chi phí tuân thủ


class TradeAgreement(BaseModel):
    """Hiệp định thương mại - Ảnh hưởng xuất nhập khẩu"""
    agreement_date: date
    agreement_name: str                 # "EVFTA", "CPTPP", "RCEP", etc.
    partner_countries: List[str]
    
    # Lợi ích thương mại
    tariff_reduction: Optional[List[str]] = None    # Các mặt hàng được giảm thuế
    market_access: Optional[str] = None             # Mở rộng thị trường
    
    # Ngành hưởng lợi
    beneficiary_sectors: Optional[List[str]] = None
    estimated_export_growth: Optional[float] = None # Tăng trưởng xuất khẩu dự kiến (%)


class GeopoliticalEvent(BaseModel):
    """Sự kiện địa chính trị - Căng thẳng, xung đột, quan hệ quốc tế"""
    event_date: date
    event_type: str                     # "Conflict", "Tension", "Alliance", "Sanction", "Diplomacy"
    title: str
    countries_involved: List[str]
    description: Optional[str] = None
    
    # Tác động kinh tế
    economic_impact: Optional[str] = None           # "Supply Chain", "Trade Disruption", "Commodity Price"
    risk_level: Optional[str] = None                # "Critical", "High", "Medium", "Low"
    
    # Ảnh hưởng cụ thể
    affected_commodities: Optional[List[str]] = None  # "Oil", "Gas", "Metal", "Food"
    affected_sectors: Optional[List[str]] = None
    supply_chain_impact: Optional[str] = None


class ElectionEvent(BaseModel):
    """Sự kiện bầu cử - Thay đổi chính quyền"""
    election_date: date
    election_type: str                  # "Presidential", "Parliamentary", "Local"
    country: str = "Vietnam"
    
    # Kết quả
    winning_party: Optional[str] = None
    policy_direction: Optional[str] = None          # "Pro-business", "Socialist", "Reform", "Conservative"
    
    # Dự đoán tác động
    expected_policy_changes: Optional[List[str]] = None
    market_sentiment: Optional[str] = None          # "Optimistic", "Pessimistic", "Uncertain"
