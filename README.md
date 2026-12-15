# Turner Connect

An internal AI assistant for Micro Turners leadership, on WhatsApp.

Turner Connect puts the company's operating picture one message or one call away. Senior management can ask a question in plain language, in English, Hindi, Punjabi or Bengali, and get a clear, sourced answer, or receive scheduled updates, without logging into any dashboard. The assistant is named Swagat.

## At a glance

| | |
| --- | --- |
| Product | Turner Connect |
| Assistant | Swagat |
| Users | Micro Turners senior management in the pilot, company-wide on the roadmap |
| Channels | WhatsApp chat and WhatsApp voice |
| Languages | English, Hindi, Punjabi, Bengali, with Haryanvi, Telugu and Tamil |
| Built on | Meta WhatsApp Cloud API, Python, a large language model, Indian-language speech |
| Status | Phase 1 built and running. Production number and voice calling pending. |

## Why Turner Connect

Today the information leadership needs lives in SAP, in Excel sheets, and with department heads, and it reaches management through scattered WhatsApp messages and calls. Getting a straight answer means chasing several people, and there is no single record of what was reported.

Turner Connect reverses that. The update comes to management: one question, one consistent answer, drawn from the same data every time, on the channel they already use. It starts with the three senior users and extends across the company as data sources are connected.

## Business impact

- One source of truth: management reads the same figures, from the same sources, every time.
- Faster decisions: the answer arrives in seconds on WhatsApp instead of waiting on a round of calls and emails.
- Less senior time spent chasing: the assistant collates, the leader simply asks.
- A record: every question and update is logged, so nothing is lost in chat threads.
- A company asset: built in-house on the company's own data, owned and extendable, not a per-seat subscription.

These are the intended outcomes of the pilot, to be measured with the leadership team.

## Who it serves

A role decides what each user sees. The pilot serves senior management, and the design extends to every role in the enterprise brief:

- Senior management: cross-plant performance, operational risks, pending approvals, KPIs.
- Plant head: their plant's status, targets and issues.
- Procurement, production, quality, maintenance, logistics, engineering, finance and HR: their own data and tools, added in later phases.

## What it does

- Answers leadership questions on WhatsApp: project and plant status, pending approvals, procurement risk, and more as sources are connected.
- Pushes scheduled or event-based updates, so management is informed without having to ask.
- Speaks on a WhatsApp call in a natural Indian-language voice, for when reading is not convenient.
- Keeps one shared view, so a question asked by message and a question asked by voice return the same answer.

## The assistant: Swagat

- Introduces itself as: "I am Swagat, an AI agent made by Swagata Banerjee, Forward Deployed Engineer at Micro Turners."
- Languages: English, Hindi, Punjabi and Bengali first, with Haryanvi, Telugu and Tamil, and code-mixed Hinglish.
- Voice: a female voice, mostly formal with a warm, helpful edge.
- Knowledge: an enterprise brief covering Micro Turners' divisions and the automotive and automation domain, spanning procurement, production, quality, maintenance, inventory, logistics, engineering, finance and HR.
- Discipline: it uses real data when a source is connected, never invents figures, and never claims an action is done unless the system confirms it.

## How it works

Two channels, one brain, one data store.

- WhatsApp chat: the Meta Cloud API delivers and receives messages, a server routes each one to the assistant, which replies or sends a scheduled update.
- Voice: a WhatsApp call carries the conversation, speech is transcribed, the assistant reasons, and the reply is spoken back.
- Shared core: one contact store, one knowledge base and one assistant, so the system grows by adding tools, not by rebuilding.

## Technology

- Backend: Python (FastAPI).
- Messaging: Meta WhatsApp Business Cloud API.
- Language and speech: a large language model for reasoning, with Indian-language speech-to-text and text-to-speech for voice.
- Token efficiency: Headroom compresses the input sent to the model, reducing cost for the same answers.
- Hosting: a cloud service, on a free tier for the pilot.

## Roadmap

1. Phase 1: WhatsApp chatbot for leadership, reading from Excel and manual inputs. Built.
2. Phase 2: SAP read access, for live plant and project figures.
3. Phase 3: WhatsApp voice calling with the speech pipeline.
4. Phase 4: proactive alerts and scheduled briefings.
5. Phase 5: department tools, role-based access and analytics, extending the same core across the company.

## Security and governance

- Role-based access: each user sees only what their role allows.
- Read and write are separated: reads answer freely, while actions that change data require a named approver and a confirmation step.
- Every action is logged for audit.
- Input validation and safeguards against prompt injection, so a forwarded message or document cannot make the assistant act outside its rules.
- Data stays on infrastructure the company accepts, in line with the DPDP Act, 2023.

## Current status

- Live: the codebase, the WhatsApp chatbot logic, Swagat's persona and knowledge base, token compression and the deployment configuration. The server boots and responds.
- Pending, and owner-dependent: verifying the production WhatsApp number (9056767577) with Meta, connecting data sources (Excel, then SAP), and building the voice pipeline for calls. A live call from the company number is a later phase. A demonstration call can be shown today through a trial telephony account.

## Setup and deployment

Prerequisites: a Meta developer app with the WhatsApp product. Optional for the pilot: a language-model API key, and a Twilio trial for the demonstration call.

1. Install: `pip install -r requirements.txt`
2. Configure: copy `.env.example` to `.env` and fill in `WHATSAPP_TOKEN`, `PHONE_NUMBER_ID`, `WABA_ID` and `VERIFY_TOKEN`. Never commit `.env`.
3. Run: `uvicorn app.main:app`
4. Webhook: set the Meta callback URL to `https://<your-host>/webhook` with your `VERIFY_TOKEN`, and subscribe to the `messages` field.
5. Deploy free: create a free Render web service from `render.yaml`, setting the environment variables there.

### Demonstration message (WhatsApp)

Until the production number is verified, Meta allows sending to test recipients only. Add your verified test number as a recipient and call `POST /demo/message`. The WhatsApp from Swagat arrives on that phone.

### Demonstration call (Twilio trial)

For a live call before the production number is verified, create a free Twilio trial, verify your test number as a caller ID, set the `TWILIO_` values in `.env`, and call `POST /demo/phone-call`. The call comes from a Twilio trial number, not from 9056767577, and speaks Swagat's introduction in an Indian-English female voice. A call from the company number is WhatsApp calling, which is Phase 3.

## Repository layout

- `app/main.py` : the web service and its endpoints.
- `app/agent.py` : Swagat, the assistant's persona, knowledge and reply logic.
- `app/whatsapp.py` : WhatsApp Cloud API messaging and the calling scaffold.
- `app/voice_twilio.py` : the trial phone-call path for demonstrations.
- `data/knowledge/master_brief.md` : the enterprise brief Swagat answers from.
- `render.yaml`, `Procfile`, `requirements.txt` : deployment and dependencies.

## Built by

Swagata Banerjee, Forward Deployed Engineer, Micro Turners.
