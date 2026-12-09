
import os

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


def generate_pr_description(diff: str) -> str:
    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=[
        {
          "role": "system",
          "content": (
              "You are a senior software engineer. "
              "Generate clear, concise, factual GitHub PR descriptions. "
              "Only describe changes supported by the supplied diff."
          ),
        },
        {
          "role": "user",
          "content": f"Generate a PR description for these code changes:\n\n{diff}",
        },
        ],
    )

    return response.choices[0].message.content or ""
