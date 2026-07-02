from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from keyboards import NavCB


def main_menu_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="📂 Kategoriyalar", callback_data=NavCB(action="categories", page=1))
    builder.button(text="🏷 Brendlar", callback_data=NavCB(action="brands", page=1))
    builder.button(text="🎁 Barcha promo kodlar", callback_data=NavCB(action="promos", page=1))
    builder.adjust(1)
    return builder.as_markup()


def categories_kb(categories: list[dict]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for cat in categories:
        builder.button(
            text=cat['name'],
            callback_data=NavCB(action="promos", entity_id=cat['id'], page=1),
        )
    builder.button(text="⬅️ Orqaga", callback_data=NavCB(action="menu"))
    builder.adjust(2)
    return builder.as_markup()


def brands_kb(brands: list[dict]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for brand in brands:
        builder.button(
            text=brand['name'],
            callback_data=NavCB(action="promos_by_brand", entity_id=brand['id'], page=1),
        )
    builder.button(text="⬅️ Orqaga", callback_data=NavCB(action="menu"))
    builder.adjust(2)
    return builder.as_markup()


def promos_list_kb(promos: list[dict], page: int, has_next: bool, has_prev: bool,
                    filter_type: str, filter_id: int | None) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for promo in promos:
        builder.button(
            text=promo['title'],
            callback_data=NavCB(action="promo_detail", entity_id=promo['id'], page=page),
        )
    builder.adjust(1)

    nav_row = []
    if has_prev:
        nav_row.append(InlineKeyboardButton(
            text="◀️",
            callback_data=NavCB(action=filter_type, entity_id=filter_id, page=page - 1).pack(),
        ))
    if has_next:
        nav_row.append(InlineKeyboardButton(
            text="▶️",
            callback_data=NavCB(action=filter_type, entity_id=filter_id, page=page + 1).pack(),
        ))
    if nav_row:
        builder.row(*nav_row)

    builder.row(InlineKeyboardButton(
        text="⬅️ Bosh menyu",
        callback_data=NavCB(action="menu").pack(),
    ))
    return builder.as_markup()


def promo_detail_kb(promo: dict, back_action: str, back_page: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    if promo.get('url'):
        builder.button(text="🔗 Saytga o'tish", url=promo['url'])
    builder.button(
        text="⬅️ Orqaga",
        callback_data=NavCB(action=back_action, page=back_page),
    )
    builder.adjust(1)
    return builder.as_markup()