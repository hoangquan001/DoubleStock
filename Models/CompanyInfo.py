from pydantic import BaseModel
from typing import Optional, List
from datetime import date

# 1.1 Thông tin doanh nghiệp mở rộng
class CompanyInfo(BaseModel):
    symbol: str
    company_name: str
    short_name: Optional[str] = None
    industry: Optional[str] = None
    sub_industry: Optional[str] = None
    exchange: Optional[str] = "HOSE"   # HOSE / HNX / UPCOM
    headquarters: Optional[str] = None
    website: Optional[str] = None
    ceo: Optional[str] = None
    founded_date: Optional[date] = None
    employees: Optional[int] = None
    listing_date: Optional[date] = None
    description: Optional[str] = None
    
    # Thông tin ảnh hưởng thị trường
    credit_rating: Optional[str] = None             # "AAA", "AA+", "BBB-", etc.
    credit_outlook: Optional[str] = None            # "Positive", "Stable", "Negative"
    listing_status: Optional[str] = None            # "Normal", "Under supervision", "Delisted"
    trading_status: Optional[str] = None            # "Active", "Suspended", "Halted"
    
    # Quan hệ thị trường
    parent_company: Optional[str] = None            # Công ty mẹ (nếu có)
    subsidiaries: Optional[List[str]] = None        # Các công ty con
    major_customers: Optional[List[str]] = None     # Khách hàng lớn (% revenue)
    major_suppliers: Optional[List[str]] = None     # Nhà cung cấp chính
    
    # Chỉ số quan trọng
    market_cap_rank: Optional[int] = None           # Xếp hạng vốn hóa
    liquidity_rank: Optional[int] = None            # Xếp hạng thanh khoản
    index_membership: Optional[List[str]] = None    # VN30, VNMidCap, VNSmallCap, VNAllShare
    
    # Rủi ro & Cảnh báo
    regulatory_warnings: Optional[List[str]] = None # Cảnh báo từ sàn/UBCK
    financial_issues: Optional[List[str]] = None    # Vấn đề tài chính
    legal_issues: Optional[List[str]] = None        # Vấn đề pháp lý
    
    # Catalyst tiềm năng
    upcoming_catalysts: Optional[List[str]] = None  # Sự kiện tích cực sắp tới
    restructuring_plans: Optional[str] = None       # Kế hoạch tái cấu trúc
