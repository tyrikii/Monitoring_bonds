from fastapi import APIRouter, Depends
from app.services.trade import execute_buy, update_position_quantity, delete_position
from app.models.portfolio import PortfolioPosition
from app.models.bond import Bond
from app.routers.auth import get_current_user

router = APIRouter(prefix="/portfolio", tags=["Portfolio"])

@router.post("/buy")
async def buy_bond(ticker: str, quantity: int, price: float, user=Depends(get_current_user)):
    return await execute_buy(str(user.id), ticker, quantity, price)

@router.put("/update")
async def update_qty(ticker: str, quantity: int, user=Depends(get_current_user)):
    """Изменить количество бумаг"""
    return await update_position_quantity(str(user.id), ticker, quantity)

@router.delete("/delete")
async def remove_pos(ticker: str, user=Depends(get_current_user)):
    """Удалить позицию из портфеля"""
    return await delete_position(str(user.id), ticker)

@router.get("/")
async def view_portfolio(user=Depends(get_current_user)):
    positions = await PortfolioPosition.find(PortfolioPosition.user_id == str(user.id)).to_list()
    result = []
    
    for pos in positions:
        # Подтягиваем текущую цену
        bond = await Bond.find_one(Bond.ticker == pos.ticker)
        current_price = bond.price_percent if bond else pos.avg_price_buy
        
        # Расчет PnL
        pnl = (current_price - pos.avg_price_buy) * pos.quantity * 10
        
        result.append({
            "ticker": pos.ticker,
            "qty": pos.quantity,
            "avg_buy": pos.avg_price_buy,
            "current_price": current_price,
            "pnl_rub": round(pnl, 2)
        })
        
    return {"positions": result}
