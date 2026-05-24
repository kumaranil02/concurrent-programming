import threading

class SquaredSumWorker(threading.Thread):
    def __init__(self, n):
        self._n = n
        super(SquaredSumWorker,self).__init__()
        self.start()
    def _cal_sum_of_squares(self):
     print(sum(i**2 for i in range(1, self._n + 1)))

    def run(self):
        self._cal_sum_of_squares()