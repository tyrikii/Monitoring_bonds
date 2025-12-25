from typing import List, Optional
from fastapi import APIRouter
from app.models.bond import Bond

router = APIRouter(prefix="/market", tags=["Market Data"])

@router.get("/bonds", response_model=List[Bond])
async def search_bonds(min_ytm: Optional[float] = None):
    query = Bond.find()
    if min_ytm is not None:
        query = query.find(Bond.ytm >= min_ytm)
    return await query.sort(-Bond.ytm).to_list()
