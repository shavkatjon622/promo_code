from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards import NavCB
from keyboards.inline import brands_kb
from api_client import api

router = Router()


@router.callback_query(NavCB.filter(F.action == "brands"))
async def show_brands(callback: CallbackQuery):
    brands = await api.get_brands()
    if not brands:
        await callback.answer("Hozircha brendlar mavjud emas.", show_alert=True)
        return

    text = "🏷 Brendni tanlang:"
    kb = brands_kb(brands)
    try:
        await callback.message.edit_text(text, reply_markup=kb)
    except Exception:
        try:
            await callback.message.delete()
        except Exception:
            pass
        await callback.message.answer(text, reply_markup=kb)
    await callback.answer()