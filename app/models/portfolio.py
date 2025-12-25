from datetime import datetime
from beanie import Document

class PortfolioPosition(Document):
    user_id: str
    ticker: str
    quantity: int = 0
    avg_price_buy: float = 0.0

    class Settings:
        name = "portfolio_positions"
        indexes = [
            [("user_id", 1), ("ticker", 1)]
        ]

class Transaction(Document):
    user_id: str
    ticker: str
    quantity: int
    price_percent: float
    total_cost_rub: float
    timestamp: datetime = datetime.now()

    class Settings:
        name = "transactions"
