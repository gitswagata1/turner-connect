"""Free-trial phone call for the demo, via Twilio.

This places an ordinary phone call (PSTN), not a WhatsApp call. On a Twilio
trial it rings from a Twilio trial number (not 9056767577), plays Twilio's
short trial notice, then speaks Swagat's introduction in an Indian-English
female voice. Use this to show a live call before the WhatsApp number is
verified. The call from the real number is WhatsApp calling (Phase 3).
"""
import httpx

from .config import settings

INTRO_TEXT = (
    "Hello, I am Swagat, an AI agent made by Swagata Banerjee, "
    "Forward Deployed Engineer at Micro Turners. This is a test call from Turner Connect."
)


def _twiml(text: str) -> str:
    return f'<Response><Say voice="Polly.Aditi" language="en-IN">{text}</Say></Response>'


def _auth():
    return (settings.twilio_account_sid, settings.twilio_auth_token)


async def place_call(to: str, text: str | None = None) -> dict:
    url = f"https://api.twilio.com/2010-04-01/Accounts/{settings.twilio_account_sid}/Calls.json"
    data = {"To": to, "From": settings.twilio_from_number, "Twiml": _twiml(text or INTRO_TEXT)}
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, data=data, auth=_auth())
        resp.raise_for_status()
        return resp.json()


async def send_sms(to: str, body: str | None = None) -> dict:
    url = f"https://api.twilio.com/2010-04-01/Accounts/{settings.twilio_account_sid}/Messages.json"
    data = {"To": to, "From": settings.twilio_from_number, "Body": body or INTRO_TEXT}
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, data=data, auth=_auth())
        resp.raise_for_status()
        return resp.json()
