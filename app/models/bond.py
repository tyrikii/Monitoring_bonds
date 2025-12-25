from datetime import datetime
from beanie import Document, Indexed

class Bond(Document):
    ticker: str = Indexed(unique=True)
    name: str
    price_percent: float
    nominal: float
    coupon_value: float
    nkd: float
    ytm: float
    duration_days: int
    updated_at: datetime = datetime.now()

    class Settings:
        name = "bonds"
