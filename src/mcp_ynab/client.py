import httpx


class YNABClient:
    """Async HTTP client for the YNAB API v1."""

    BASE_URL = "https://api.ynab.com/v1"

    def __init__(self, token: str):
        self._client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            headers={"Authorization": f"Bearer {token}"},
            timeout=30.0,
        )

    async def get(self, path: str, params: dict | None = None) -> dict:
        response = await self._client.get(path, params=params)
        response.raise_for_status()
        return response.json()["data"]

    async def post(self, path: str, json: dict | None = None) -> dict:
        response = await self._client.post(path, json=json)
        response.raise_for_status()
        return response.json()["data"]

    async def put(self, path: str, json: dict | None = None) -> dict:
        response = await self._client.put(path, json=json)
        response.raise_for_status()
        return response.json()["data"]

    async def patch(self, path: str, json: dict | None = None) -> dict:
        response = await self._client.patch(path, json=json)
        response.raise_for_status()
        return response.json()["data"]

    async def delete(self, path: str) -> dict:
        response = await self._client.delete(path)
        response.raise_for_status()
        return response.json()["data"]
