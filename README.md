# Turner Connect

An internal WhatsApp assistant for Micro Turners leadership. The agent is **Swagat**, made by Swagata Banerjee, Forward Deployed Engineer at Micro Turners. It answers in English, Hindi, Punjabi and Bengali (also Haryanvi, Telugu and Tamil), pushes updates to senior management on WhatsApp chat, and (after setup) places WhatsApp voice calls with a female, mostly formal voice.

This repository is the real Phase 1 code: a working WhatsApp chatbot on the Meta Cloud API, Swagat's persona and knowledge base, and the scaffolding for WhatsApp calling. It runs on a free cloud host.

## What works today vs what needs your setup

- Works in code: receiving WhatsApp messages, replying as Swagat, and sending a message or update to a number (for example 7584908435). With an LLM key set, Swagat answers across the automotive and automation domain in the user's language, using the master brief as knowledge.
- Needs your one-time setup (only you can do these): verify the number, create and connect the Meta app, add your access token, deploy to a free host.
- Scaffolded, finished in Phase 3: WhatsApp calling. Meta gives only the raw call audio, so the voice brain (speech to text, Swagat, text to speech) connects to that stream. The call endpoints are stubbed with the right shape and marked TODO.

## The honest blocker

Nobody can send a real message from 9056767577 until two things are true: the number shows Verified in Meta Business, and a valid access token is set in the environment. Both are yours to do. Do not paste the token into chat or commit it to git.

## Setup, step by step

1. Verify the number
   - In Meta Business Suite, open WhatsApp accounts, select +91 90567 67577, and click Verify now. Enter the code sent by SMS or call.

2. Get your credentials from the Meta app
   - In developers.facebook.com, open your app, add the WhatsApp product, and note the Phone number ID and the WhatsApp Business Account ID.
   - Generate an access token. For a real deployment use a System User token so it does not expire.

3. Configure the project
   - Copy `.env.example` to `.env` and fill in the values. Keep `.env` out of git (it is already in `.gitignore`).
   - Optional: set an LLM key, base URL and model to switch Swagat from rule-based replies to full automotive knowledge. A free-tier Indic model (for example Sarvam) suits the language needs.

4. Run locally to test
   - `pip install -r requirements.txt`
   - `uvicorn app.main:app --reload`
   - Expose it with a free tunnel for the webhook: `ngrok http 8000`.

5. Connect the webhook in Meta
   - In the app's WhatsApp configuration, set the Callback URL to `https://<your-host>/webhook` and the Verify token to the `VERIFY_TOKEN` you chose. Subscribe to the `messages` field.

6. Send the first real message to your phone
   - Until business verification is complete, Meta allows sending only to numbers added as test recipients. Add 7584908435 as an allowed recipient in the app.
   - Trigger it: `POST https://<your-host>/demo/message`. Your phone at 7584908435 receives a WhatsApp from Swagat.

7. Deploy free
   - Push to GitHub (the repo can be public, but never commit `.env`).
   - On Render, create a free Web Service from the repo. Set the environment variables from your `.env`. The `Procfile` runs the app. Use the Render URL as your webhook.

## Free phone-call demo (Twilio trial)

For a real call you can show before the WhatsApp number is verified, Turner Connect can place an ordinary phone call through a Twilio free trial. It rings 7584908435 from a Twilio trial number (not from 9056767577), plays Twilio's short trial notice, then speaks Swagat's introduction in an Indian-English female voice.

Setup, all free and yours to do (about 15 minutes):
1. Create a free Twilio trial account and verify 7584908435 as a verified caller ID (trial accounts can only call verified numbers).
2. Copy your Account SID, Auth Token and trial number into `.env` (the TWILIO_ variables).
3. Trigger it: `POST /demo/phone-call`. Your phone rings and Swagat speaks. `POST /demo/sms` sends a text the same way.

Be honest about this in the demo: this call comes from a Twilio trial number, not from 9056767577. A call from your own number is WhatsApp calling, which is the Phase 3 build below.

## WhatsApp calling (Phase 3)

- Business-initiated calling works in India but needs the recipient to grant call permission first. `POST /demo/call-permission` sends that request to 7584908435.
- After the person allows it, `POST /demo/call` starts the call. Connecting live AI audio needs the media stream wired to speech to text, Swagat, and text to speech, in a female and mostly formal voice. That media piece is the Phase 3 build and is marked TODO in `app/whatsapp.py`.
- Reference: Meta Cloud API Calling docs.

## Knowledge and languages

- Swagat's knowledge base is `data/knowledge/master_brief.md`, the Micro Turners agent brief. The system prompt in `app/agent.py` loads it so Swagat answers across procurement, production, quality, maintenance, inventory, logistics, engineering, finance and HR.
- Languages, in priority order: English, Hindi, Punjabi, Bengali; also Haryanvi, Telugu, Tamil, and code-mixed Hinglish.

## Data (Phase 2)

Swagat's answers in v1 use a sample status file. Phase 2 connects real sources: Excel or CSV exports first, then SAP read access. See `app/agent.py`.

## Token optimization (Headroom)

Turner Connect uses Headroom (`headroom-ai`) to compress what Swagat sends the model (system prompt, knowledge, tool output) before each call, cutting input tokens for the same answers. It runs in-process on your host, so no prompt or data leaves the machine. The call is wrapped in `app/agent.py`, and falls back to raw messages if the package is absent. To get the same saving in any other project, add `headroom-ai` and wrap the model messages: `compress(messages, model=...).messages`.

## Security

- Never commit `.env` or tokens.
- The webhook validates the verify token. Add Meta signature verification before production.
- Separate read from write: reads answer freely; writes (tickets, POs) must require a named approver. Not enabled in v1.
