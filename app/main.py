import asyncio
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from app.db.mongodb import init_db
from app.routers import auth, market, portfolio
from app.services.market_math import update_market_data_task

app = FastAPI(title="Bond Yield Monitor")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(market.router)
app.include_router(portfolio.router)

@app.on_event("startup")
async def on_startup():
    print("--- [System] Starting up... ---")
    await init_db()
    print("--- [Database] Connected to MongoDB ---")
    asyncio.create_task(update_market_data_task())
    print("--- [Background] Market data updater started ---")

@app.get("/")
async def read_root():
    file_path = "frontend/index.html"
    if not os.path.exists(file_path):
        return {"error": "Файл 'frontend/index.html' не найден. Поместите его в папку 'frontend' рядом с 'app'."}
    return FileResponse(file_path)
