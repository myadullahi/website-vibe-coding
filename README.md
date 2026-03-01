# Celestial Retreat LLC – FastAPI Site

FastAPI-powered website for **Celestial Retreat LLC**, a Mercedes Sprinter van rental company. Features a celestial/planetary theme, multiple pages, and an AI chatbot for customer service.

## Pages

- **Home** (`/`) – Welcome and hero
- **About** (`/about`) – Company story and values
- **The Van** (`/van`) – Mercedes Sprinter details
- **Rates** (`/rates`) – Pricing options
- **Gallery** (`/gallery`) – Van and trip photos
- **FAQ** (`/faq`) – Common questions
- **Contact** (`/contact`) – Get in touch

## Chatbot (Customer Service)

A floating chat widget connects to OpenAI (GPT) or Anthropic (Claude) for customer questions. Set one of these environment variables:

```bash
# Option 1: OpenAI (ChatGPT)
export OPENAI_API_KEY="sk-..."

# Option 2: Anthropic (Claude) - used if OpenAI is not set
export ANTHROPIC_API_KEY="sk-ant-..."
```

If neither is set, the chat will show a message asking you to configure an API key.

## Setup

```bash
cd /Users/mohmmadibegum/Documents/GenAI/website-vibe-coding
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/
