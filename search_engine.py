
from ddgs import DDGS
from urllib.parse import urlparse


def is_valid_result(url):
    """Reject advertising redirects and invalid URLs."""

    if not url:
        return False

    parsed = urlparse(url)
    hostname = (parsed.hostname or "").lower()

    if parsed.scheme not in ("http", "https"):
        return False

    blocked_domains = [
        "bing.com",
        "doubleclick.net",
        "googleadservices.com"
    ]

    if any(
        hostname == domain or hostname.endswith("." + domain)
        for domain in blocked_domains
    ):
        return False

    return True


def search_web(query, max_results=5):
    """Search the web and return direct article links."""

    results = []

    try:
        with DDGS() as ddgs:
            search_results = ddgs.text(
                query,
                max_results=max_results + 5,
                backend="google"
            )

            for result in search_results:

                url = result.get("href", "")

                if not is_valid_result(url):
                    continue

                results.append({
                    "title": result.get("title", ""),
                    "url": url,
                    "snippet": result.get("body", "")
                })

                if len(results) >= max_results:
                    break

    except Exception as error:
        print(f"Search error: {error}")

    return results


if __name__ == "__main__":

    question = input("What would you like to research? ").strip()

    if not question:
        print("Please enter a search question.")
    else:
        results = search_web(question)

        print("\nWEB SEARCH RESULTS")
        print("=" * 60)

        if not results:
            print("No valid search results found.")
        else:
            for number, result in enumerate(results, start=1):
                print(f"\nResult {number}")
                print(f"Title: {result['title']}")
                print(f"URL: {result['url']}")
                print(f"Summary: {result['snippet']}")
