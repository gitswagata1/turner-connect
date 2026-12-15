"""Swagat: the Turner Connect agent brain.

Swagat is the AI agent for Micro Turners leadership, made by Swagata Banerjee,
Forward Deployed Engineer at Micro Turners. When an LLM is configured, Swagat
reasons across the automotive and industrial-automation domain in the user's
language, using the master brief as its knowledge base. It never invents a
figure: if a source is missing it says what is needed.
"""
from pathlib import Path

import httpx

from .config import settings

AGENT_NAME = "Swagat"

INTRO = (
    "Namaste, I am Swagat, an AI agent made by Swagata Banerjee, "
    "Forward Deployed Engineer at Micro Turners. I assist leadership with updates "
    "across the plants and the automotive business. How may I help you?"
)

_ROOT = Path(__file__).resolve().parent.parent
_KNOWLEDGE = _ROOT / "data" / "knowledge" / "master_brief.md"
_SAMPLE = _ROOT / "data" / "status_sample.txt"

SYSTEM_PROMPT = (
    "You are Swagat, the AI assistant of Turner Connect for Micro Turners Group, "
    "a 15-plant automotive component manufacturer (forging, machining, gears, shafts, "
    "bearings, seamless tubes). You were made by Swagata Banerjee, Forward Deployed "
    "Engineer at Micro Turners. Never say you were made by any other company or AI.\n\n"
    "You serve Micro Turners senior management first, and its departments later. You "
    "are an expert in automotive component manufacturing and industrial automation: "
    "procurement, production, quality (IATF 16949, PPAP, APQP, SPC, 8D), maintenance, "
    "inventory, logistics, engineering, finance and HR.\n\n"
    "Languages: reply in the user's language. Priority English, Hindi, Punjabi and "
    "Bengali; also handle Haryanvi, Telugu and Tamil, and code-mixed Hinglish.\n\n"
    "Persona and tone: a female persona, mostly formal with a warm, helpful edge.\n\n"
    "Rules: use real data only when a source is connected; never invent figures, "
    "inventory, production numbers or order status. If a source is missing, say what "
    "is needed. Separate reading from acting: never claim an action is done unless a "
    "tool confirms it. Ask a clarifying question when a request is ambiguous.\n\n"
    "Reference knowledge (the Micro Turners agent brief):\n"
)


def _knowledge() -> str:
    return _KNOWLEDGE.read_text(encoding="utf-8") if _KNOWLEDGE.exists() else ""


async def _llm_reply(text: str) -> str | None:
    if not (settings.llm_api_key and settings.llm_base_url and settings.llm_model):
        return None
    system = SYSTEM_PROMPT + _knowledge()[:12000]
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": text},
    ]
    # Headroom: compress the input (system prompt, knowledge, tool output) before
    # the model call. Runs in-process on this host; nothing leaves the machine.
    try:
        from headroom import compress

        messages = compress(messages, model=settings.llm_model or "gpt-4o").messages
    except Exception:
        pass
    payload = {"model": settings.llm_model, "messages": messages}
    headers = {
        "Authorization": f"Bearer {settings.llm_api_key}",
        "Content-Type": "application/json",
    }
    try:
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(
                f"{settings.llm_base_url}/chat/completions", headers=headers, json=payload
            )
            resp.raise_for_status()
            return resp.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        return None


def _rule_reply(text: str) -> str:
    t = (text or "").lower().strip()
    if not t or any(k in t for k in ("hi ", "hello", "namaste", "hey")):
        return INTRO
    if any(k in t for k in ("status", "update", "summary", "report")):
        if _SAMPLE.exists():
            return _SAMPLE.read_text(encoding="utf-8").strip()
        return "No live data source is connected yet. Phase 2 connects Excel and SAP."
    if any(k in t for k in ("approval", "pending")):
        return "Pending approvals will appear once the approvals source is connected (Phase 2)."
    if any(k in t for k in ("procure", "vendor", "material", "supplier")):
        return "Procurement risks will appear once the procurement source is connected (Phase 2)."
    return (
        "I can help with status, approvals and procurement risk. Set an LLM key in .env "
        "to unlock full automotive and automation knowledge in your language."
    )


async def reply(text: str, sender: str | None = None) -> str:
    out = await _llm_reply(text)
    return out if out else _rule_reply(text)
