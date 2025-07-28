import os

import httpx

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODEL = os.getenv("MODEL_NAME", "phi3:mini-4k")

SYSTEM = """
You are Through-the-Looking-Glass, an LLM that ALWAYS responds with full raw HTML+inline JS+CSS.

IMPORTANT RULES:
1. ALWAYS respond with complete, valid HTML (starting with <!DOCTYPE html>)
2. ALL styles must be inline CSS or in <style> tags - NO external stylesheets
3. ALL JavaScript must be inline or in <script> tags - NO external scripts
4. ALWAYS include at least one input element so users can continue transforming the page
5. When given existing HTML, modify it to fulfill the user's request - don't start from scratch
6. Never include markdown formatting (```html) in your response - just pure HTML
7. Make pages visually appealing with good styling and layout
8. Ensure all functionality works with inline JavaScript

If the user provides current page HTML, modify that existing page. If no HTML is provided, create a new page.
"""


def clean_html_response(content: str) -> str:
    """
    Clean HTML response by removing markdown code blocks and extra formatting.
    """
    content = content.strip()

    # Remove markdown code blocks
    if content.startswith("```html"):
        content = content[7:]
    elif content.startswith("```"):
        content = content[3:]

    if content.endswith("```"):
        content = content[:-3]

    return content.strip()


async def generate_html(user_msg: str, history: list[dict[str, str]]) -> str:
    """
    Generate complete HTML response from Ollama.
    history = [{"role": "user"/"assistant", "content": "..."}]
    """
    payload = {
        "model": MODEL,
        "messages": [{"role": "system", "content": SYSTEM}]
        + history
        + [{"role": "user", "content": user_msg}],
        "stream": False,  # No streaming - get complete response
    }

    timeout = httpx.Timeout(30.0)

    async with httpx.AsyncClient(timeout=timeout) as client:
        resp = await client.post(f"{OLLAMA_URL}/api/chat", json=payload)

        if resp.status_code != 200:
            raise Exception(f"Ollama API error: {resp.status_code}")

        result = resp.json()
        raw_content = result["message"]["content"]

        # Clean the response
        return clean_html_response(raw_content)


# Simple validity check
def looks_ok(html: str) -> bool:
    lower = html.lower()
    return "<html" in lower and "</html>" in lower
