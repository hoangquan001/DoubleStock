from pydantic import BaseModel
from typing import Optional
from datetime import date

class FinancialReport(BaseModel):
    """Báo cáo tài chính - Yếu tố cốt lõi ảnh hưởng giá cổ phiếu"""
    symbol: str
    report_date: date
    period: str                        # "Q1", "Q2", "Q3", "Q4", "FY"
    year: int
    
    # Kết quả kinh doanh
    revenue: Optional[float] = None             # Doanh thu thuần
    gross_profit: Optional[float] = None        # Lợi nhuận gộp
    operating_profit: Optional[float] = None    # Lợi nhuận hoạt động
    net_profit: Optional[float] = None          # Lợi nhuận sau thuế
    ebitda: Optional[float] = None              # Thu nhập trước lãi vay, thuế, khấu hao
    
    # Bảng cân đối kế toán
    total_assets: Optional[float] = None        # Tổng tài sản
    current_assets: Optional[float] = None      # Tài sản ngắn hạn
    fixed_assets: Optional[float] = None        # Tài sản dài hạn
    total_liabilities: Optional[float] = None   # Tổng nợ phải trả
    current_liabilities: Optional[float] = None # Nợ ngắn hạn
    long_term_debt: Optional[float] = None      # Nợ dài hạn
    equity: Optional[float] = None              # Vốn chủ sở hữu
    
    # Lưu chuyển tiền tệ
    operating_cash_flow: Optional[float] = None # Dòng tiền hoạt động kinh doanh
    investing_cash_flow: Optional[float] = None # Dòng tiền đầu tư
    financing_cash_flow: Optional[float] = None # Dòng tiền tài chính
    free_cash_flow: Optional[float] = None      # Dòng tiền tự do
    
    # Chỉ số tài chính quan trọng
    eps: Optional[float] = None                 # Thu nhập trên mỗi cổ phiếu
    roe: Optional[float] = None                 # Tỷ suất sinh lời trên vốn chủ (%)
    roa: Optional[float] = None                 # Tỷ suất sinh lời trên tổng tài sản (%)
    roic: Optional[float] = None                # Tỷ suất sinh lời trên vốn đầu tư (%)
    gross_margin: Optional[float] = None        # Biên lợi nhuận gộp (%)
    operating_margin: Optional[float] = None    # Biên lợi nhuận hoạt động (%)
    net_margin: Optional[float] = None          # Biên lợi nhuận ròng (%)
    
    # Chỉ số thanh khoản & nợ
    current_ratio: Optional[float] = None       # Khả năng thanh toán hiện hành
    quick_ratio: Optional[float] = None         # Khả năng thanh toán nhanh
    debt_to_equity: Optional[float] = None      # Tỷ số nợ/vốn chủ
    debt_to_assets: Optional[float] = None      # Tỷ số nợ/tổng tài sản
    interest_coverage: Optional[float] = None   # Khả năng thanh toán lãi vay
    
    # Chỉ số định giá (nếu có giá thị trường)
    pe_ratio: Optional[float] = None            # P/E - Giá/Thu nhập
    pb_ratio: Optional[float] = None            # P/B - Giá/Sổ sách
    ps_ratio: Optional[float] = None            # P/S - Giá/Doanh thu
    
    # Tăng trưởng (YoY - Year over Year)
    revenue_growth_yoy: Optional[float] = None  # Tăng trưởng doanh thu (%)
    profit_growth_yoy: Optional[float] = None   # Tăng trưởng lợi nhuận (%)
    eps_growth_yoy: Optional[float] = None      # Tăng trưởng EPS (%)
