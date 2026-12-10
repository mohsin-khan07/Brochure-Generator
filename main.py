import json
from pathlib import Path
from llm.client import filter_relevant_links
from scraper.website_scraper import WebsiteScraper

url = "https://suncitysignageart.com/"

website_data = []
relevant_links = [
    "https://suncitysignageart.com/services/",
    "https://suncitysignageart.com/work/",
    "https://suncitysignageart.com/about-us/",
    "https://suncitysignageart.com/contact/",
    "https://suncitysignageart.com/services/flex-printing/",
    "https://suncitysignageart.com/services/glow-sign-boards/",
    "https://suncitysignageart.com/services/vinyl-printing/",
]


def get_relevant_links(url):
    relevant_links_dict = filter_relevant_links(url)
    relevant_links = relevant_links_dict["links"]
    return relevant_links


def scrap_website_content(links):
    for link in links:
        try:
            print(f"Scraping: {link}")
            page_content = WebsiteScraper(link).get_content()
            website_data.append(page_content)
        except Exception as e:
            print(f"Error scraping {link}: {e}")

    output_path = Path(__file__).resolve().parent / "data" / "website_content.json"

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(website_data, file, indent=4, ensure_ascii=False)

    print("Website scraping completed!")


# relevant_links = get_relevant_links(url)
scrap_website_content(relevant_links)
