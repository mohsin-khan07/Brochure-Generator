import os
from dotenv import load_dotenv
from openai import OpenAI
from scraper.website_scraper import WebsiteScraper
from pathlib import Path
import json

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# ollama_client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
gemini_client = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/", api_key=api_key
)
model = "gemini-3.8-flash"


def filter_relevant_links(url) -> list[str]:
    links = WebsiteScraper(url).get_links()

    prompt_path = (
        Path(__file__).resolve().parent.parent / "prompts" / "filter_links.txt"
    )
    filter_links_prompt = prompt_path.read_text(encoding="utf-8")
    user_prompt = f"Base URL: {url} Links:{links}"

    response = gemini_client.chat.completions.create(
        model=model,
        reasoning_effort="none",
        messages=[
            {"role": "system", "content": filter_links_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    result = response.choices[0].message.content

    filtered_links = (
        result.strip()
        .removeprefix("```json")
        .removeprefix("```")
        .removesuffix("```")
        .strip()
    )

    filtered_links_json = json.loads(filtered_links)

    return filtered_links_json


def brochure_generator(website_content):
    prompt_path = (
        Path(__file__).resolve().parent.parent / "prompts" / "brochure_prompt.txt"
    )
    brochure_prompt = prompt_path.read_text(encoding="utf-8")
    user_prompt = f"Website Content: {website_content}"

    response = gemini_client.chat.completions.create(
        model=model,
        reasoning_effort="none",
        messages=[
            {"role": "system", "content": brochure_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    brochure_md = response.choices[0].message.content

    return brochure_md
