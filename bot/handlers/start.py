from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from keyboards import NavCB
from keyboards.inline import main_menu_kb

router = Router()

WELCOME_TEXT = (
    "👋 Xush kelibsiz!\n\n"
    "Bu yerda siz turli brendlarning aktual promo kodlarini topishingiz mumkin.\n"
    "Quyidagi menyudan boshlang:"
)


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(WELCOME_TEXT, reply_markup=main_menu_kb())


@router.callback_query(NavCB.filter(F.action == "menu"))
async def show_menu(callback: CallbackQuery):
    try:
        await callback.message.edit_text(WELCOME_TEXT, reply_markup=main_menu_kb())
    except Exception:
        try:
            await callback.message.delete()
        except Exception:
            pass
        await callback.message.answer(WELCOME_TEXT, reply_markup=main_menu_kb())
    await callback.answer()