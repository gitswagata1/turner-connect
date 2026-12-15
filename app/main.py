"""Turner Connect: FastAPI app. Swagat on WhatsApp, with a Twilio phone-call demo."""
from fastapi import FastAPI, Request, Response, Query

from .agent import reply, INTRO
from .config import settings
from .whatsapp import send_text, request_call_permission, initiate_call
from .voice_twilio import place_call, send_sms

app = FastAPI(title="Turner Connect", description="Swagat, the Micro Turners leadership assistant")


@app.get("/")
async def root():
    return {"app": "Turner Connect", "agent": "Swagat", "status": "ok"}


@app.get("/webhook")
async def verify(
    hub_mode: str | None = Query(None, alias="hub.mode"),
    hub_challenge: str | None = Query(None, alias="hub.challenge"),
    hub_verify_token: str | None = Query(None, alias="hub.verify_token"),
):
    if hub_mode == "subscribe" and hub_verify_token == settings.verify_token:
        return Response(content=hub_challenge or "", media_type="text/plain")
    return Response(status_code=403)


@app.post("/webhook")
async def receive(req: Request):
    data = await req.json()
    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            for msg in change.get("value", {}).get("messages", []):
                frm = msg.get("from")
                if msg.get("type") == "text" and frm:
                    answer = await reply(msg["text"]["body"], frm)
                    await send_text(frm, answer)
    return {"status": "ok"}


# WhatsApp demo (from 9056767577, once verified + token set).
@app.post("/demo/message")
async def demo_message(to: str | None = None):
    target = to or settings.demo_recipient
    body = "Namaste, this is Swagat from Turner Connect. Your daily update is ready. Reply 'status' for the summary."
    return await send_text(target, body)


@app.post("/demo/call-permission")
async def demo_call_permission(to: str | None = None):
    return await request_call_permission(to or settings.demo_recipient)


@app.post("/demo/call")
async def demo_call(to: str | None = None):
    return await initiate_call(to or settings.demo_recipient)


# Phone-call demo via Twilio trial (rings from a Twilio number, not 9056767577).
@app.post("/demo/phone-call")
async def demo_phone_call(to: str | None = None):
    return await place_call(to or settings.demo_recipient)


@app.post("/demo/sms")
async def demo_sms(to: str | None = None):
    return await send_sms(to or settings.demo_recipient)
