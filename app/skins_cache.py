import time
import httpx
from cachetools import TTLCache

# 24 saat cache
_cache = TTLCache(maxsize=1, ttl=24 * 60 * 60)

VALORANT_API_SKINS_URL = "https://valorant-api.com/v1/weapons/skins"

async def get_skins_map() -> dict[str, str]:
    if "skins_map" in _cache:
        return _cache["skins_map"]

    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.get(VALORANT_API_SKINS_URL)
        r.raise_for_status()
        data = r.json().get("data", [])
        skins_map = {}
        for s in data:
            uuid = (s.get("uuid") or "").lower()
            name = s.get("displayName") or "Unknown Skin"
            if uuid:
                skins_map[uuid] = name

    _cache["skins_map"] = skins_map
    return skins_map