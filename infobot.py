from openai import OpenAI
import asyncio
from aiogram import Bot, Dispatcher, types
from database import add_client, get_clients

BOT_TOKEN = "8775952432:AAETfqG51vPB-tbJoDiFCwg0GiPXSmFBJXA"

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def ask_ai(message):
    response = client.chat.completions.create(
        model="google/gemma-3-4b",
        messages=[
            {"role": "system", "content": "You are a helpful business assistant."},
            {"role": "user", "content": message}
        ]
    )
    return response.choices[0].message.content


@dp.message()
async def handle_message(message: types.Message):
    text = message.text.lower()

    if "add client" in text:
        # очень простой парсинг
        parts = message.text.split()
        name = parts[2]
        date = parts[3]
        time = parts[4]

        add_client(name, date, time)

        await message.answer("✅ Client added!")
        return
    
    if "show clients" in text:
        clients = get_clients()

        if not clients:
            await message.answer("No clients yet")
            return

        result = ""
        for c in clients:
            result += f"{c[1]} - {c[2]} {c[3]}\n"

        await message.answer(result)
        return
    
    else:
        user_text = message.text
    
        reply = ask_ai(user_text)
    
        await message.answer(reply)

async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())