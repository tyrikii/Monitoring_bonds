from fastapi import HTTPException
from app.models.bond import Bond
from app.models.portfolio import PortfolioPosition, Transaction

async def execute_buy(user_id: str, ticker: str, quantity: int, price_input: float):
    # Проверка облигации
    bond = await Bond.find_one(Bond.ticker == ticker)
    if not bond:
        raise HTTPException(status_code=404, detail="Bond not found")
    
    # Расчет стоимости
    full_price_one = (price_input / 100 * bond.nominal) + bond.nkd
    total_cost = full_price_one * quantity
    
    # Сохранение транзакции (истории)
    tx = Transaction(
        user_id=user_id,
        ticker=ticker,
        quantity=quantity,
        price_percent=price_input,
        total_cost_rub=total_cost
    )
    await tx.save()
    
    # Обновление портфеля (Upsert)
    pos = await PortfolioPosition.find_one(
        PortfolioPosition.user_id == user_id, 
        PortfolioPosition.ticker == ticker
    )
    
    if not pos:
        pos = PortfolioPosition(
            user_id=user_id, ticker=ticker, quantity=quantity, avg_price_buy=price_input
        )
    else:
        # Пересчет средней цены
        total_quantity = pos.quantity + quantity
        new_avg = ((pos.avg_price_buy * pos.quantity) + (price_input * quantity)) / total_quantity
        pos.quantity = total_quantity
        pos.avg_price_buy = round(new_avg, 2)
    
    await pos.save()
    return {"total_cost_rub": round(total_cost, 2), "new_position": pos}

async def update_position_quantity(user_id: str, ticker: str, new_quantity: int):
    """Изменяет количество бумаг в позиции"""
    pos = await PortfolioPosition.find_one(
        PortfolioPosition.user_id == user_id, 
        PortfolioPosition.ticker == ticker
    )
    
    if not pos:
        raise HTTPException(status_code=404, detail="Position not found")
        
    if new_quantity <= 0:
        # Если 0 или меньше — удаляем позицию
        await pos.delete()
        return {"status": "deleted", "ticker": ticker}
        
    pos.quantity = new_quantity
    await pos.save()
    return {"status": "updated", "new_quantity": new_quantity}

async def delete_position(user_id: str, ticker: str):
    """Полностью удаляет позицию"""
    pos = await PortfolioPosition.find_one(
        PortfolioPosition.user_id == user_id, 
        PortfolioPosition.ticker == ticker
    )
    if not pos:
        raise HTTPException(status_code=404, detail="Position not found")
        
    await pos.delete()
    return {"status": "deleted", "ticker": ticker}
