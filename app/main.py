import json

from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader, select_autoescape

from app.llm import generate_html, looks_ok

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
env = Environment(
    loader=FileSystemLoader("app/templates"),
    autoescape=select_autoescape(["html", "xml"]),
)

QUOTES = [
    "Curiouser and curiouser!",
    "We're all mad here.",
    "It's no use going back to yesterday…",
    "Who in the world am I? Ah, that's the great puzzle.",
]


@app.get("/", response_class=HTMLResponse)
async def root():
    tmpl = env.get_template("index.html")
    import random

    return tmpl.render(quote=random.choice(QUOTES))


@app.post("/api/generate")
async def generate_endpoint(message: str = Form(...), history_json: str = Form("[]")):
    history = json.loads(history_json)

    try:
        html_content = await generate_html(message, history)

        # Final sanity check; attempt self-repair if needed
        if not looks_ok(html_content):
            history.append({"role": "assistant", "content": html_content})
            history.append({"role": "user", "content": "Please repair the HTML."})
            html_content = await generate_html("Please repair the HTML.", history)

        return {"html": html_content}

    except Exception as e:
        return {"error": str(e)}
