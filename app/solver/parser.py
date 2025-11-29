import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def parse_question(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")

    # Extract visible text
    text = soup.get_text(" ", strip=True)

    submit_url = None

    # 1️⃣ Extract from <span class="origin">
    for span in soup.find_all("span", {"class": "origin"}):
        origin = span.text.strip()
        if origin:
            submit_url = origin + "/submit"

    # 2️⃣ Extract absolute submit URLs present in raw HTML
    if not submit_url:
        matches = re.findall(r"https://[A-Za-z0-9\.\-:/_]+/submit", html)
        if matches:
            submit_url = matches[0]

    # 3️⃣ Extract /submit from ANY <a> tag (not just the first)
    if not submit_url:
        for a in soup.find_all("a", href=True):
            href = a["href"].strip()
            if href.endswith("/submit"):      # match "/submit"
                submit_url = href
                break

    return {
        "text": text,
        "submit_url": submit_url
    }
