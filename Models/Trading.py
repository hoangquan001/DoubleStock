from pydantic import BaseModel
from datetime import date

class ForeignTrading(BaseModel):
    symbol: str
    date: date
    buy_volume: int
    sell_volume: int
    net_volume: int                    # = buy - sell
    net_value: float


class ProprietaryTrading(BaseModel):
    symbol: str
    date: date
    buy_value: float
    sell_value: float
    net_value: float
