import re
import os
import requests
from app.utils.table_utils import table_to_df, sum_column
from app.utils.pdf_reader import extract_pdf_tables, extract_pdf_text


def download_file(url: str, filename: str):
    r = requests.get(url)
    r.raise_for_status()
    with open(filename, "wb") as f:
        f.write(r.content)
    return filename


def solve_task(text: str):
    text_lower = text.lower()

    if "sum of" in text_lower and "value" in text_lower:
        return {"action": "compute_sum"}

    if "scrape" in text_lower and "secret code" in text_lower:
        return {"action": "scrape_secret"}

    return {"action": "unknown"}

async def scrape_secret(playwright_page, url: str):
    # Playwright page must load the URL
    await playwright_page.goto(url, wait_until="networkidle")
    html = await playwright_page.content()

    # Extract numbers
    import re
    nums = re.findall(r"\d+", html)

    if not nums:
        raise ValueError("No secret code found on scrape page")

    return nums[0]  # first number is the real secret



def process_sum(pdf_url: str):
    # Download
    path = download_file(pdf_url, "temp.pdf")

    # Extract tables
    tables = extract_pdf_tables(path)

    if not tables:
        raise ValueError("No tables found in PDF.")

    df = table_to_df(tables[0])

    result = sum_column(df, "value")

    return result
