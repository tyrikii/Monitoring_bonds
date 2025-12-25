import asyncio
from datetime import datetime
from app.models.bond import Bond

async def update_market_data_task():
    while True:
        print("[Market Service] Fetching data from MOEX...")

        mock_data = [
            {"ticker": "SU26207", "name": "ОФЗ 26207", "price": 95.5, "coupon": 40.5},
            {"ticker": "GAZP-34", "name": "Газпром БО-34", "price": 98.2, "coupon": 35.0},
        ]

        nominal = 1000

        for item in mock_data:
            nkd = item["coupon"] * 0.45
            ytm = (item["coupon"] / item["price"]) * 100 + (100 - item["price"])

            bond = await Bond.find_one(Bond.ticker == item["ticker"])
            if not bond:
                bond = Bond(
                    ticker=item["ticker"],
                    name=item["name"],
                    nominal=nominal,
                    price_percent=item["price"],
                    coupon_value=item["coupon"],
                    nkd=nkd,
                    ytm=round(ytm, 2),
                    duration_days=720,
                )
            else:
                bond.price_percent = item["price"]
                bond.nkd = nkd
                bond.ytm = round(ytm, 2)
                bond.updated_at = datetime.now()

            await bond.save()

        await asyncio.sleep(3600)
