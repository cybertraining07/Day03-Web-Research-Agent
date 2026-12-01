
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


def read_webpage(url, max_chars=12000):
    """Extract readable article content from an HTML webpage."""

    parsed_url = urlparse(url)

    if parsed_url.scheme not in ("http", "https"):
        return {
            "url": url,
            "title": "",
            "content": "",
            "error": "Only HTTP and HTTPS URLs are supported."
        }

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )
        response.raise_for_status()

        if "text/html" not in response.headers.get(
            "Content-Type", ""
        ).lower():
            raise ValueError("URL did not return HTML content.")

        soup = BeautifulSoup(response.text, "html.parser")

        title = (
            soup.title.get_text(strip=True)
            if soup.title else "Untitled webpage"
        )

        # Remove irrelevant page elements.
        for element in soup([
            "script", "style", "nav", "footer",
            "header", "aside", "form"
        ]):
            element.decompose()

        # Prefer article content, then main content.
        content_area = (
            soup.find("article")
            or soup.find("main")
            or soup.body
            or soup
        )

        paragraphs = content_area.find_all(
            ["h1", "h2", "h3", "p"]
        )

        content = "\n".join(
            element.get_text(" ", strip=True)
            for element in paragraphs
            if element.get_text(strip=True)
        )

        content = content[:max_chars]

        if not content.strip():
            return {
                "url": url,
                "title": title,
                "content": "",
                "error": "No readable article content found."
            }

        return {
            "url": url,
            "title": title,
            "content": content,
            "error": None
        }

    except (requests.RequestException, ValueError) as error:
        return {
            "url": url,
            "title": "",
            "content": "",
            "error": str(error)
        }


if __name__ == "__main__":

    webpage_url = input("Enter a webpage URL: ").strip()
    result = read_webpage(webpage_url)

    if result["error"]:
        print("\nERROR")
        print(result["error"])
    else:
        print("\nARTICLE SUCCESSFULLY READ")
        print("=" * 60)
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("\nARTICLE CONTENT")
        print("-" * 60)
        print(result["content"])
