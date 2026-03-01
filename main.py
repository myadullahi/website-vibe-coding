import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI(title="Celestial Retreat LLC")

templates = Jinja2Templates(directory="templates")

# Shared context for all pages
def page_context():
    return {
        "business_name": "Celestial Retreat LLC",
        "tagline": "Mercedes Sprinter Van Rentals for Elevated Getaways",
    }


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, **page_context()},
    )


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse(
        "about.html",
        {"request": request, **page_context()},
    )


@app.get("/van", response_class=HTMLResponse)
async def van(request: Request):
    return templates.TemplateResponse(
        "van.html",
        {"request": request, **page_context()},
    )


@app.get("/rates", response_class=HTMLResponse)
async def rates(request: Request):
    return templates.TemplateResponse(
        "rates.html",
        {"request": request, **page_context()},
    )


@app.get("/contact", response_class=HTMLResponse)
async def contact(request: Request):
    return templates.TemplateResponse(
        "contact.html",
        {"request": request, **page_context()},
    )


@app.get("/faq", response_class=HTMLResponse)
async def faq(request: Request):
    return templates.TemplateResponse(
        "faq.html",
        {"request": request, **page_context()},
    )


@app.get("/gallery", response_class=HTMLResponse)
async def gallery(request: Request):
    return templates.TemplateResponse(
        "gallery.html",
        {"request": request, **page_context()},
    )


# Chat API for customer service
class ChatRequest(BaseModel):
    message: str


CHAT_SYSTEM_PROMPT = """You are a friendly customer service assistant for Celestial Retreat LLC, a van rental company that rents out a Mercedes Sprinter van for road trips, retreats, and getaways. You help answer questions about:
- The Mercedes Sprinter van (features, amenities, capacity)
- Rental rates and availability
- Booking process and policies
- General inquiries about the service

Be helpful, concise, and professional. If you don't have specific information (e.g., exact pricing or availability), suggest they contact the company directly or visit the relevant page on the website. Keep responses focused and under 150 words when possible."""


@app.post("/api/chat")
async def chat(req: ChatRequest):
    reply = None
    error = None

    # Try OpenAI first if key is set
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=openai_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": CHAT_SYSTEM_PROMPT},
                    {"role": "user", "content": req.message},
                ],
                max_tokens=300,
            )
            reply = response.choices[0].message.content
        except Exception as e:
            error = str(e)

    # Fall back to Anthropic if OpenAI failed or not configured
    if reply is None and error is None:
        anthropic_key = os.getenv("ANTHROPIC_API_KEY")
        if anthropic_key:
            try:
                from anthropic import Anthropic
                client = Anthropic(api_key=anthropic_key)
                response = client.messages.create(
                    model="claude-3-5-haiku-20241022",
                    max_tokens=300,
                    system=CHAT_SYSTEM_PROMPT,
                    messages=[{"role": "user", "content": req.message}],
                )
                reply = response.content[0].text
            except Exception as e:
                error = str(e)

    if reply is None:
        return {
            "reply": None,
            "error": error or "No API key configured. Set OPENAI_API_KEY or ANTHROPIC_API_KEY in your environment."
        }

    return {"reply": reply, "error": None}


app.mount("/static", StaticFiles(directory="static"), name="static")
