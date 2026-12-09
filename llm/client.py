import os
from dotenv import load_dotenv
from openai import OpenAI
from scraper.website_scraper import WebsiteScraper

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# ollama_client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
gemini_client = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/", api_key=api_key
)


def filter_relevant_links(url) -> list[str]:
    links = WebsiteScraper(url).get_links()
    # Add logic here to filter relevant links
    user_prompt = f"Base URL: {url} Links:{links}"
    return links


# def generate_brochure():
