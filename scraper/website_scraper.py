import requests
from bs4 import BeautifulSoup

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
    )
}
NOISE_TAGS = ("script", "style", "img", "input", "nav", "footer")


class WebsiteScraper:
    def __init__(
        self,
        url: str,
        headers: dict | None = None,
        timeout: int = 10,
        max_chars: int = 2000,
    ):
        self.url = url
        self.headers = headers or DEFAULT_HEADERS
        self.timeout = timeout
        self.max_chars = max_chars
        self._soup = None

    def _get_soup(self) -> BeautifulSoup:
        if self._soup is None:
            response = requests.get(
                self.url, headers=self.headers, timeout=self.timeout
            )
            response.raise_for_status()
            self._soup = BeautifulSoup(response.text, "html.parser")
        return self._soup

    def get_links(self) -> list[str]:
        soup = self._get_soup()
        links = [link.get("href") for link in soup.find_all("a", href=True)]
        return links

    def get_content(self) -> str:
        soup = self._get_soup()

        title = soup.title.string if soup.title else ""

        description_tag = soup.find("meta", attrs={"name": "description"})
        description = description_tag.get("content", "") if description_tag else ""

        for tag in NOISE_TAGS:
            for element in soup.find_all(tag):
                element.decompose()

        main_content = soup.find("main") or soup.find("article") or soup.body
        content = (
            main_content.get_text(separator=" ", strip=True) if main_content else ""
        )

        return {
            "url": self.url,
            "title": title,
            "description": description,
            "content": content,
        }
