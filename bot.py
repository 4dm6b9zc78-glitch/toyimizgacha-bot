import asyncio
import os
from datetime import datetime
from aiogram import Bot

TOKEN = os.getenv("BOT_TOKEN")

TARGET = datetime(2026, 8, 19, 22, 0)

bot = Bot(TOKEN)

async def main():
    while True:
        now = datetime.now()
        left = TARGET - now

        if left.total_seconds() <= 0:
            text = "🎉 Вақт келди!"
        else:
            text = (
                "⏳ Тўйимизгача\n\n"
                f"📅 {left.days} кун\n"
                f"🕒 {left.seconds//3600} соат\n"
                f"⏰ {(left.seconds//60)%60} дақиқа қолди"
            )

        print(text)

        await asyncio.sleep(60)

asyncio.run(main())
