import argparse
import requests
import json
import urllib.parse
from bs4 import BeautifulSoup

# ---------------- CONFIG ----------------
MAX_PAGES = 3          # limits crawling (fast & safe)
MAX_LINKS_PER_PAGE = 5 # limits links per page
REQUEST_TIMEOUT = 10
MIN_TEXT_LENGTH = 15   # reduced so output is guaranteed
# ---------------------------------------

visited = set()


def crawl(url, base):
    """
    Fetch a page, extract meaningful text and internal links.
    Always returns (texts, links).
    """
    if url in visited:
        return [], []

    visited.add(url)

    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        soup = BeautifulSoup(response.text, "html.parser")
    except Exception:
        return [], []

    # Extract meaningful content including h4 tags
    content = soup.find_all(["h1", "h2", "h3", "h4", "p", "li"])
    texts = []
    for c in content:
        text = c.get_text(strip=True)
        if len(text) > MIN_TEXT_LENGTH:
            texts.append(text)

    # Extract limited internal links
    links = []
    for a in soup.find_all("a", href=True)[:MAX_LINKS_PER_PAGE]:
        link = urllib.parse.urljoin(base, a["href"])
        if link.startswith(base):
            links.append(link)

    return texts, links


def extract_modules(start_url):
    """
    Crawl documentation and infer modules & submodules.
    """
    base = start_url
    queue = [start_url]
    data = {}

    while queue and len(visited) < MAX_PAGES:
        current = queue.pop(0)
        texts, links = crawl(current, base)

        if not texts:
            continue

        for text in texts:
            module_key = text.split(".")[0][:60]

            if module_key not in data:
                data[module_key] = []

            data[module_key].append(text)

        for link in links:
            if link not in visited:
                queue.append(link)

    # Build structured output
    output = []

    for module, descriptions in list(data.items())[:5]:
        output.append(
            {
                "module": module,
                "Description": descriptions[0],
                "Submodules": {
                    f"Submodule {i+1}": descriptions[i]
                    for i in range(1, min(4, len(descriptions)))
                }
            }
        )

    return output


def main():
    parser = argparse.ArgumentParser(description="Pulse Module Extraction AI Agent")
    parser.add_argument("--urls", nargs="+", required=True)
    args = parser.parse_args()

    final_result = []

    for url in args.urls:
        visited.clear()  # reset for each URL
        final_result.extend(extract_modules(url))

    print(json.dumps(final_result, indent=2))


if __name__ == "__main__":
    main()
