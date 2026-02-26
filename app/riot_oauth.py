import secrets
from urllib.parse import urlencode
from .settings import settings

# NOT: Riot OAuth endpointlerini Riot dokümantasyonundan alıp buraya koyacaksın.
# Doküman: OAuth Client Documentation / RSO :contentReference[oaicite:4]{index=4}
RIOT_AUTHORIZE_URL = "https://auth.riotgames.com/authorize"   # örnek/placeholder
RIOT_TOKEN_URL = "https://auth.riotgames.com/token"           # örnek/placeholder

_state_store: dict[str, dict] = {}

def create_auth_url() -> tuple[str, str]:
    state = secrets.token_urlsafe(24)
    # PKCE önerilir (mobile için). Buraya code_verifier/challenge eklersin.
    _state_store[state] = {}

    params = {
        "client_id": settings.riot_client_id,
        "redirect_uri": settings.riot_redirect_uri,
        "response_type": "code",
        "scope": "openid",  # ihtiyaç oldukça genişletilir
        "state": state,
    }
    return f"{RIOT_AUTHORIZE_URL}?{urlencode(params)}", state

def pop_state(state: str) -> dict | None:
    return _state_store.pop(state, None)