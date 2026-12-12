import json
from pathlib import Path
from markdown_pdf import MarkdownPdf, Section
from llm.client import filter_relevant_links, brochure_generator
from scraper.website_scraper import WebsiteScraper

url = "https://suncitysignageart.com/"

website_data = []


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


def load_website_content():
    file_path = Path(__file__).parent / "data" / "website_content.json"
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_brochure():
    website_data = load_website_content()

    if not website_data:
        print("Error: No website data found!")
        return

    website_content = json.dumps(website_data, ensure_ascii=False, indent=2)

    brochure_md = brochure_generator(website_content)

    output_path = Path(__file__).parent / "outputs" / "brochure.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(brochure_md, encoding="utf-8")


def load_brochure_markdown():
    file_path = Path(__file__).parent / "outputs" / "brochure.md"
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def convert_brochure_to_pdf():
    pdf = MarkdownPdf(toc_level=2)
    brochure_md = load_brochure_markdown()

    if not brochure_md:
        print("Error: No brochure markdown found!")
        return

    output_file = Path(__file__).parent / "outputs" / "brochure.pdf"
    output_file.parent.mkdir(parents=True, exist_ok=True)

    pdf.add_section(Section(brochure_md))
    pdf.save(output_file)


relevant_links = get_relevant_links(url)
scrap_website_content(relevant_links)
generate_brochure()
convert_brochure_to_pdf()
