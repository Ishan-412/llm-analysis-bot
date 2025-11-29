import time
from app.utils.logger import logger

class Timer:
    def __init__(self, limit_seconds: int):
        self.start = time.time()
        self.limit = limit_seconds

    def check(self):
        if time.time() - self.start > self.limit:
            logger.error("Time limit exceeded.")
            raise TimeoutError("3-minute limit exceeded")
