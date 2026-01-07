from pydantic import BaseModel
from typing import Optional
from datetime import date

class CorporateEvent(BaseModel):
    symbol: str
    event_date: date
    event_type: str                    # "Cổ tức", "Phát hành thêm", "M&A", "Thay CEO"
    title: str
    description: Optional[str] = None
    impact_estimation: Optional[str] = None   # "Positive", "Negative", "Neutral"
