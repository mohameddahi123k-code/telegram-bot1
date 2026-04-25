from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import asyncio

# بياناتك
TOKEN = "8678140736:AAFaZE8Oy6SauukpHDx-GmtOYtrSgT0Ez68"
ADMIN_ID = 5442526439  # اكتب الايدي بتاعك

bot = Bot(token=TOKEN)
dp = Dispatcher()

# الباقات (تقدر تعدلها)
prices = {
    "100": 100,
    "250": 245,
    "500": 480
}

# كيبورد الباقات
def packages_kb():
    kb = InlineKeyboardMarkup(inline_keyboard=[])
    for stars, price in prices.items():
        kb.inline_keyboard.append([
            InlineKeyboardButton(
                text=f"{stars} ⭐ - {price} جنيه",
                callback_data=f"buy_{stars}"
            )
        ])
    return kb

# بدء البوت
@dp.message(F.text == "/start")
async def start(msg: types.Message):
    await msg.answer(
        "👋 اهلا بيك في متجر النجوم ⭐\n\nاختار الباقة:",
        reply_markup=packages_kb()
    )

# اختيار باقة
@dp.callback_query(F.data.startswith("buy_"))
async def buy(call: types.CallbackQuery):
    stars = call.data.split("_")[1]
    price = prices[stars]

    await call.message.answer(
        f"💳 حول {price} جنيه على الرقم:\n"
        f"010XXXXXXXX\n\n"
        f"📸 وبعد التحويل ابعت صورة هنا للتأكيد"
    )

# استقبال صورة الدفع
@dp.message(F.photo)
async def receive_photo(msg: types.Message):
    user_id = msg.from_user.id

    # أزرار للأدمن
    admin_kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ تأكيد", callback_data=f"ok_{user_id}"),