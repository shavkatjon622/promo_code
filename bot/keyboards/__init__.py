from aiogram.filters.callback_data import CallbackData


class NavCB(CallbackData, prefix="nav"):
    action: str                # menu | categories | brands | promos | promo_detail
    entity_id: int | None = None
    page: int = 1