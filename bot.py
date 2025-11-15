import os
import json
from aiogram import Bot, Dispatcher, executor, types

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

ORDERS_FILE = "orders.json"

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer(
        "🌴 *Sahab Dates – طلای شیرین جنوب ایران*

"
        "Language / اللغة / زبان:
"
        "🇮🇷 فارسی → /fa
"
        "🇬🇧 English → /en
"
        "🇸🇦 العربية → /ar",
        parse_mode="Markdown"
    )

@dp.message_handler(commands=['fa'])
async def fa_menu(message: types.Message):
    await message.answer(
        "🍯 انتخاب محصول:
1️⃣ مضافتی
2️⃣ استعمران
3️⃣ پیارم
"
        "برای ثبت سفارش بنویس: `/order نوع_خرما مقدار_کیلوگرم کشور_مقصد`",
        parse_mode="Markdown"
    )

@dp.message_handler(commands=['en'])
async def en_menu(message: types.Message):
    await message.answer(
        "🍯 Choose product:
1️⃣ Mozafati
2️⃣ Estemran
3️⃣ Piarom
"
        "To order type: `/order product_name quantity country`",
        parse_mode="Markdown"
    )

@dp.message_handler(commands=['ar'])
async def ar_menu(message: types.Message):
    await message.answer(
        "🍯 اختر المنتج:
1️⃣ مضافتی
2️⃣ استعمران
3️⃣ پیارم
"
        "لطلب اكتب: `/order اسم_التمر الكمية الدولة`",
        parse_mode="Markdown"
    )

@dp.message_handler(commands=['order'])
async def order(message: types.Message):
    try:
        _, product, qty, country = message.text.split(maxsplit=3)
        order_data = {
            "user_id": message.from_user.id,
            "username": message.from_user.username,
            "product": product,
            "quantity": qty,
            "country": country
        }
        
        if not os.path.exists(ORDERS_FILE):
            with open(ORDERS_FILE, "w") as f:
                json.dump([], f)
        with open(ORDERS_FILE, "r") as f:
            orders = json.load(f)
        orders.append(order_data)
        with open(ORDERS_FILE, "w") as f:
            json.dump(orders, f, indent=2)

        await message.answer(
            f"✅ سفارش ثبت شد:
محصول: {product}
مقدار: {qty}kg
کشور: {country}

"
            "۵۰٪ پیش‌پرداخت پس از تأیید ارسال می‌شود."
        )
        if ADMIN_ID:
            try:
                await bot.send_message(
                    ADMIN_ID,
                    f"📢 *New Order*
User: @{message.from_user.username}
Product: {product}
Qty: {qty}kg
Country: {country}",
                    parse_mode="Markdown"
                )
            except Exception:
                pass
    except Exception:
        await message.answer("❌ فرمت دستور اشتباه است.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
