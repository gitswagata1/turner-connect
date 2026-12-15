"""Meta WhatsApp Cloud API calls for Turner Connect.

Messaging is fully implemented. Calling endpoints are scaffolded with the
correct shape; wiring live AI audio to the call media stream is the Phase 3
build (speech to text, Swagata, text to speech). See the Meta Cloud API
Calling docs for the current payloads.
"""
import httpx

from .config import settings


def _base() -> str:
    return f"https://graph.facebook.com/{settings.graph_version}/{settings.phone_number_id}"


def _headers() -> dict:
    return {
        "Authorization": f"Bearer {settings.whatsapp_token}",
        "Content-Type": "application/json",
    }


async def send_text(to: str, body: str) -> dict:
    """Send a plain WhatsApp text. Works inside the 24 hour window or to a test recipient."""
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": body},
    }
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(f"{_base()}/messages", headers=_headers(), json=payload)
        resp.raise_for_status()
        return resp.json()


async def send_template(to: str, name: str, lang: str = "en_US", components: list | None = None) -> dict:
    """Send an approved template. Needed to start a conversation outside the 24 hour window."""
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "template",
        "template": {"name": name, "language": {"code": lang}},
    }
    if components:
        payload["template"]["components"] = components
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(f"{_base()}/messages", headers=_headers(), json=payload)
        resp.raise_for_status()
        return resp.json()


async def request_call_permission(to: str, body: str = "Allow Turner Connect (Swagata) to call you on WhatsApp?") -> dict:
    """Ask the user to grant call permission. Required before a business initiated call."""
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "interactive",
        "interactive": {
            "type": "call_permission_request",
            "body": {"text": body},
            "action": {"name": "call_permission_request"},
        },
    }
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(f"{_base()}/messages", headers=_headers(), json=payload)
        resp.raise_for_status()
        return resp.json()


async def initiate_call(to: str) -> dict:
    """Start a business initiated WhatsApp call. Requires a valid call permission.

    TODO (Phase 3): connecting the call audio to the AI voice loop needs the
    SDP/WebRTC media exchange described in the Meta Calling API. This stub sends
    the connect action only; the media bridge is the next build.
    """
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "action": "connect",
    }
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(f"{_base()}/calls", headers=_headers(), json=payload)
        resp.raise_for_status()
        return resp.json()
