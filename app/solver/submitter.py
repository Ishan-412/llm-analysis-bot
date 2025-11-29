from app.utils.http import post

def submit_answer(submit_url: str, payload: dict):
    return post(submit_url, payload)
