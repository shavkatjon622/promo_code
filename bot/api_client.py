import httpx
from config import API_BASE_URL


class ApiClient:
    def __init__(self):
        self.base_url = API_BASE_URL.rstrip('/') + '/'  # doim oxirida / bilan tugasin

    async def _get(self, path: str, params: dict | None = None) -> dict:
        async with httpx.AsyncClient(base_url=self.base_url, timeout=10) as client:
            response = await client.get(path, params=params)
            response.raise_for_status()
            return response.json()

    async def get_categories(self) -> list[dict]:
        data = await self._get('categories/')          # boshida / yo'q
        return data.get('results', data)

    async def get_brands(self) -> list[dict]:
        data = await self._get('brands/')               # boshida / yo'q
        return data.get('results', data)

    async def get_promos(self, category_id: int | None = None,
                          brand_id: int | None = None, page: int = 1) -> dict:
        params = {'page': page}
        if category_id:
            params['category'] = category_id
        if brand_id:
            params['brand'] = brand_id
        return await self._get('promos/', params=params)   # boshida / yo'q

    async def get_promo_detail(self, promo_id: int) -> dict:
        return await self._get(f'promos/{promo_id}/')      # boshida / yo'q


api = ApiClient()