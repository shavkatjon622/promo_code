from aiogram import Router, F
from aiogram.types import CallbackQuery
from config import PAGE_SIZE
from keyboards import NavCB
from keyboards.inline import promos_list_kb, promo_detail_kb
from api_client import api
import httpx
from aiogram.types import BufferedInputFile

router = Router()


async def _render_promo_list(callback: CallbackQuery, category_id=None, brand_id=None, page=1):
    data = await api.get_promos(category_id=category_id, brand_id=brand_id, page=page)
    promos = data.get('results', data if isinstance(data, list) else [])

    if not promos and page == 1:
        await callback.answer("Hozircha promo kodlar mavjud emas.", show_alert=True)
        return

    has_next = bool(data.get('next')) if isinstance(data, dict) else False
    has_prev = bool(data.get('previous')) if isinstance(data, dict) else False

    filter_type = "promos_by_brand" if brand_id else "promos"
    filter_id = brand_id or category_id

    text = "🎁 Promo kodlar:" if promos else "Boshqa sahifa mavjud emas."
    kb = promos_list_kb(promos, page, has_next, has_prev, filter_type, filter_id)

    try:
        await callback.message.edit_text(text, reply_markup=kb)
    except Exception:
        # Oldingi xabar rasm (photo) bo'lgan bo'lishi mumkin — edit_text ishlamaydi,
        # shuning uchun eskisini o'chirib, yangisini yuboramiz
        try:
            await callback.message.delete()
        except Exception:
            pass
        await callback.message.answer(text, reply_markup=kb)

    await callback.answer()


@router.callback_query(NavCB.filter(F.action == "promos"))
async def show_promos(callback: CallbackQuery, callback_data: NavCB):
    await _render_promo_list(
        callback,
        category_id=callback_data.entity_id,
        page=callback_data.page,
    )


@router.callback_query(NavCB.filter(F.action == "promos_by_brand"))
async def show_promos_by_brand(callback: CallbackQuery, callback_data: NavCB):
    await _render_promo_list(
        callback,
        brand_id=callback_data.entity_id,
        page=callback_data.page,
    )


@router.callback_query(NavCB.filter(F.action == "promo_detail"))
async def show_promo_detail(callback: CallbackQuery, callback_data: NavCB):
    promo = await api.get_promo_detail(callback_data.entity_id)

    text = (
        f"<b>{promo['title']}</b>\n\n"
        f"{promo.get('description', '')}\n\n"
        f"🎟 Kod: <code>{promo['code']}</code>\n"
        f"🏷 Brend: {promo['brand']['name']}\n"
        f"📂 Kategoriya: {promo['category']['name']}"
    )
    if promo.get('expires_at'):
        text += f"\n⏳ Amal qilish muddati: {promo['expires_at'][:10]}"

    kb = promo_detail_kb(promo, back_action="promos", back_page=callback_data.page)

    try:
        await callback.message.delete()
    except Exception:
        pass

    image_url = promo.get('image')
    photo_sent = False

    if image_url:
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                resp = await client.get(image_url)
                resp.raise_for_status()
                image_bytes = resp.content

            photo_file = BufferedInputFile(image_bytes, filename="promo.jpg")
            await callback.message.answer_photo(
                photo=photo_file, caption=text, reply_markup=kb,
            )
            photo_sent = True
        except Exception as e:
            print(f"Image download/send failed: {e}")  # debugging uchun

    if not photo_sent:
        await callback.message.answer(text, reply_markup=kb)

    await callback.answer()