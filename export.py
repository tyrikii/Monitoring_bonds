import asyncio
from motor.motor_asyncio import AsyncIOMotorClient

# Настройки подключения
MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "bond_market_db"

async def print_collection(db, collection_name):
    print(f"\n--- КОЛЛЕКЦИЯ: {collection_name} ---")
    count = 0
    async for doc in db[collection_name].find():
        print(doc)
        count += 1
    if count == 0:
        print("(пусто)")

async def main():
    # Подключаемся
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[DB_NAME]
    
    # Выводим данные
    await print_collection(db, "users")
    await print_collection(db, "bonds")
    await print_collection(db, "portfolio_positions")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(main())
