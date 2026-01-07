from pydantic import BaseModel
from typing import Optional, List
from datetime import date

class Shareholder(BaseModel):
    name: str
    type: str                          # "Cá nhân", "Tổ chức", "NN"
    ownership_percent: float           # % cổ phần nắm giữ
    shares_held: Optional[int] = None

class ShareholderStructure(BaseModel):
    symbol: str
    report_date: date
    total_shares: int
    major_shareholders: List[Shareholder]
    foreign_ownership_limit: Optional[float] = None
    current_foreign_ownership: Optional[float] = None
