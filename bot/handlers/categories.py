from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards import NavCB
from keyboards.inline import categories_kb
from api_client import api

router = Router()


@router.callback_query(NavCB.filter(F.action == "categories"))
async def show_categories(callback: CallbackQuery):
    categories = await api.get_categories()
    if not categories:
        await callback.answer("Hozircha kategoriyalar mavjud emas.", show_alert=True)
        return

    text = "📂 Kategoriyani tanlang:"
    kb = categories_kb(categories)
    try:
        await callback.message.edit_text(text, reply_markup=kb)
    except Exception:
        try:
            await callback.message.delete()
        except Exception:
            pass
        await callback.message.answer(text, reply_markup=kb)
    await callback.answer()