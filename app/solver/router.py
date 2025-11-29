from app.utils.logger import logger
from app.utils.timer import Timer
from app.solver.fetcher import fetch_quiz_page
from app.solver.parser import parse_question
from app.solver.processor import solve_task, process_sum
from app.solver.answer_builder import build_answer
from app.solver.submitter import submit_answer
from app.models.quiz_models import SolveResponse
from app.config import TIMEOUT_SECONDS

import re
from urllib.parse import urljoin
from playwright.async_api import async_playwright
import app.solver.processor as processor


async def solve_quiz(request):
    timer = Timer(TIMEOUT_SECONDS)

    current_url = request.url
    final_response = SolveResponse()

    while True:
        timer.check()

        logger.info(f"Fetching quiz: {current_url}")
        html = await fetch_quiz_page(current_url)

        print("===== HTML START =====")
        print(html)
        print("===== HTML END =====")

        data = parse_question(html)
        text = data["text"]
        submit_url = data["submit_url"]
        print("DETECTED SUBMIT URL:", submit_url)
        if submit_url and submit_url.startswith("/"):
            from urllib.parse import urljoin
            submit_url = urljoin(current_url, submit_url)



        if not submit_url:
            return SolveResponse(correct=False, reason="Submit URL not found")

        # Detect task type
        task = solve_task(text)

        # -----------------------
        # 1️⃣ CASE: SUM COMPUTATION
        # -----------------------
        if task["action"] == "compute_sum":
            m = re.search(r"https?://[^\s]+\.pdf", text)
            if not m:
                return SolveResponse(correct=False, reason="No PDF found")
            pdf_url = m.group(0)

            answer = process_sum(pdf_url)

        # -----------------------
        # 2️⃣ CASE: SCRAPE SECRET CODE
        # -----------------------
        elif task["action"] == "scrape_secret":
            # Find scrape link
            m = re.search(r'href="([^"]*demo-scrape-data[^"]*)"', html)
            if not m:
                return SolveResponse(correct=False, reason="Scrape-data link not found")

            scrape_url = m.group(1)

            # Convert to absolute URL
            if scrape_url.startswith("/"):
                scrape_url = urljoin(current_url, scrape_url)

            # Visit scrape page using Playwright
            async with async_playwright() as pw:
                browser = await pw.chromium.launch(headless=True)
                page = await browser.new_page()
                answer = await processor.scrape_secret(page, scrape_url)
                await browser.close()

        # -----------------------
        # 3️⃣ UNKNOWN TASK
        # -----------------------
        else:
            answer = "UNKNOWN_TASK"

        # Build answer payload
        payload = build_answer(
            request.email,
            request.secret,
            current_url,
            answer
        )

        logger.info("Submitting answer...")
        resp = submit_answer(submit_url, payload)

        final_response.correct = resp.get("correct")
        final_response.reason = resp.get("reason")
        current_url = resp.get("url")

        if not current_url:
            return final_response
