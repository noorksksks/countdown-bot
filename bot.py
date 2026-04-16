import asyncio
import datetime
from telegram import Bot

TOKEN = "8483596913:AAFaN-UtqnETiDte2XnDSSahUGaVEo_mUMg"
CHANNEL_ID = "@jwabkihna1"

target = datetime.datetime(2026, 6, 13, 0, 0, 0)

async def main():
    bot = Bot(token=TOKEN)

    msg = await bot.send_message(
        chat_id=CHANNEL_ID,
        text="⏳ بدأ العد التنازلي..."
    )

    msg_id = msg.message_id

    while True:
        now = datetime.datetime.now()
        diff = target - now

        days = diff.days
        hours, rem = divmod(diff.seconds, 3600)
        minutes, seconds = divmod(rem, 60)

        text = f"""⏳ العد التنازلي:
📅 {days} يوم
⏰ {hours} ساعة
⏳ {minutes} دقيقة
⏱ {seconds} ثانية"""

        await bot.edit_message_text(
            chat_id=CHANNEL_ID,
            message_id=msg_id,
            text=text
        )

        await asyncio.sleep(60)

if __name__ == "__main__":
    asyncio.run(main())
