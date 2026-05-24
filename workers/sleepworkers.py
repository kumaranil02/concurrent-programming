import threading
import time 

class sleepWorker(threading.Thread):
    def __init__(self, seconds):
        self._seconds = seconds
        super(sleepWorker,self).__init__()
        self.start()

    def _sleep_a_little(self):
        time.sleep(self._seconds)

    def run(self):
        self._sleep_a_little()