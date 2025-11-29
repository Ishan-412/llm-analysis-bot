def build_answer(email: str, secret: str, url: str, answer):
    return {
        "email": email,
        "secret": secret,
        "url": url,
        "answer": answer
    }
