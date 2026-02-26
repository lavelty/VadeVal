from .skins_cache import get_skins_map

async def format_shop_offers(raw_offers: list[dict]) -> list[dict]:
    skins_map = await get_skins_map()
    out = []
    for o in raw_offers:
        item_id = (o.get("itemId") or "").lower()
        out.append({
            "name": skins_map.get(item_id, item_id),
            "priceVp": o.get("priceVp"),
        })
    return out