
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
  raise ValueError("GEMINI_API_KEY is missing from .env")

client = OpenAI(
  api_key=api_key,
  base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

PROMPT_PATH = Path(__file__).resolve().parent.parent / "prompts" / "pr_description.txt"


def load_system_prompt() -> str:
  if not PROMPT_PATH.exists():
    raise FileNotFoundError(f"System prompt not found: {PROMPT_PATH}")

  return PROMPT_PATH.read_text(encoding="utf-8").strip()


def generate_pr_description(diff: str) -> str:
  system_prompt = load_system_prompt()

  response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
      {
        "role": "system",
        "content": system_prompt,
      },
      {
        "role": "user",
        "content": f"Generate a PR description for these code changes:\n\n{diff}",
      },
    ],
  )

  return response.choices[0].message.content or ""
