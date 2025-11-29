from app.utils.headless import load_page

async def fetch_quiz_page(url: str) -> str:
    return await load_page(url)
