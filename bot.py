import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message, WebAppInfo

WEB_APP_URL = "https://kz5ch9pw6j-spec.github.io/heart-app/"


def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Відкрити серце",
                    web_app=WebAppInfo(url=WEB_APP_URL),
                )
            ]
        ]
    )


async def main() -> None:
    token = os.environ["BOT_TOKEN"]
    bot = Bot(token=token)
    dp = Dispatcher()

    @dp.message(CommandStart())
    async def cmd_start(message: Message) -> None:
        await message.answer(
            "Натисни кнопку нижче, щоб відкрити анімацію:",
            reply_markup=main_keyboard(),
        )

    @dp.message(F.text)
    async def fallback(message: Message) -> None:
        await message.answer("Напиши /start, щоб відкрити кнопку.")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
