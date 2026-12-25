"""Minimal client for any OpenAI-compatible /chat/completions endpoint."""
import json
import os
import urllib.request


def chat(messages):
    request = urllib.request.Request(
        os.environ.get("LLM_BASE_URL", "https://api.groq.com/openai/v1") + "/chat/completions",
        data=json.dumps({"model": os.environ.get("LLM_MODEL", "openai/gpt-oss-20b"),
                         "temperature": 0, "messages": messages}).encode(),
        headers={"Authorization": f"Bearer {os.environ['LLM_API_KEY']}",
                 "Content-Type": "application/json", "User-Agent": "agent/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)["choices"][0]["message"]["content"]
