import asyncio
import logging
from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import (
    Message, 
    WebAppInfo, 
    InlineKeyboardMarkup, 
    InlineKeyboardButton, 
    PreCheckoutQuery, 
    BotCommand,
    CallbackQuery
)
from aiogram.filters import CommandStart
from aiogram.fsm.storage.memory import MemoryStorage

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = "8611018141:AAEyrJ8NZHucgXrQA9_cHU40a_4P7xTG-Zk"
MINI_APP_URL = "https://bot-telegram-12.netlify.app" 

# KANAL USERNAMEI (Faqat username o'zi)
CHANNELS = ["@silksong_uzb"] 
CHANNELS = ["@silksong_uzb"] 
CHANNELS = ["@silksong_uzb"] 

router = Router()
dp = Dispatcher(storage=MemoryStorage())

async def check_subscription(bot: Bot, user_id: int):
    for channel in CHANNELS:
        try:
            member = await bot.get_chat_member(chat_id=channel, user_id=user_id)
            if member.status in ["left", "kicked"]:
                return False
        except Exception as e:
            logging.error(f"Xatolik: {e}")
            return False
    return True

@router.message(CommandStart())
async def cmd_start(message: Message, bot: Bot):
    user_id = message.from_user.id
    if await check_subscription(bot, user_id):
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🛒 Do'konni ochish", web_app=WebAppInfo(url=MINI_APP_URL))]
        ])
        await message.answer(f"👋 Xush kelibsiz! Do'kon tayyor:", reply_markup=keyboard)
    else:
        buttons = [
            [InlineKeyboardButton(text="📢 Kanalga a'zo bo'lish", url="https://t.me/silksong_uzb")],
            [InlineKeyboardButton(text="✅ Tekshirish", callback_data="check_sub")]
        ]
        await message.answer("❌ Botdan foydalanish uchun kanalga a'zo bo'ling:", 
                            reply_markup=InlineKeyboardMarkup(inline_keyboard=buttons))

@router.callback_query(F.data == "check_sub")
async def callback_check_sub(callback: CallbackQuery, bot: Bot):
    if await check_subscription(bot, callback.from_user.id):
        await callback.message.delete()
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🛒 Do'konni ochish", web_app=WebAppInfo(url=MINI_APP_URL))]
        ])
        await callback.message.answer("✅ Rahmat! Endi do'kondan foydalanishingiz mumkin:", reply_markup=keyboard)
    else:
        await callback.answer("⚠️ Siz hali a'zo emassiz!", show_alert=True)

# To'lov qismlari...
@router.pre_checkout_query()
async def pre_checkout_handler(pre_checkout_query: PreCheckoutQuery, bot: Bot):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@router.message(F.successful_payment)
async def success_payment(message: Message):
    await message.answer("✅ To'lov muvaffaqiyatli!")

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp.include_router(router)
    await bot.set_my_commands([BotCommand(command="start", description="Boshlash")])
    await dp.start_polling(bot, allowed_updates=["message", "pre_checkout_query", "callback_query"])

if __name__ == "__main__":
    asyncio.run(main())