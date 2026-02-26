from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from .riot_oauth import create_auth_url, pop_state
from .settings import settings
from .skins_cache import get_skins_map

app = FastAPI()

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/auth/start")
def auth_start():
    url, state = create_auth_url()
    return {"authUrl": url, "state": state}

@app.get("/auth/callback")
def auth_callback(code: str | None = None, state: str | None = None, error: str | None = None):
    if error:
        raise HTTPException(400, f"OAuth error: {error}")
    if not code or not state:
        raise HTTPException(400, "Missing code/state")

    st = pop_state(state)
    if st is None:
        raise HTTPException(400, "Invalid state")

    # TODO: Burada Riot token endpointine code exchange yapıp
    # access/refresh token alacaksın (server-side).
    # Sonra kendi session token/JWT üretip app’e döneceksin.

    session_token = "TEMP_SESSION_TOKEN"

    # App'e deep link ile dön
    return RedirectResponse(f"{settings.app_deeplink_scheme}://auth?token={session_token}")

@app.get("/metadata/skins")
async def skins():
    return await get_skins_map()

@app.get("/shop")
async def shop():
    # TODO: Kullanıcının session token'ını doğrula.
    # TODO: Riot/Valorant servisinden raw shop data çek.
    # Şimdilik demo:
    demo_raw = [
        {"itemId": "ef564ec3-497c-3038-543e-eb94bbe46437", "priceVp": 1775},
    ]
    skins_map = await get_skins_map()
    return [{
        "name": skins_map.get(demo_raw[0]["itemId"].lower(), demo_raw[0]["itemId"]),
        "priceVp": demo_raw[0]["priceVp"]
    }]