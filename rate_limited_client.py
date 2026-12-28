import time, requests
class Client:
    def __init__(self, rate=5):
        self.rate = rate
        self.last = 0
    def get(self, url):
        wait = 1 / self.rate - (time.time() - self.last)
        if wait > 0: time.sleep(wait)
        self.last = time.time()
        return requests.get(url)
