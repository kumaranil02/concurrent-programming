import threading
from bs4 import BeautifulSoup
from lxml import html
import requests
import random
import time
from queue import Empty



class YahooFinancePriceScheduler(threading.Thread):
    def __init__(self, input_queue,output_queue ,**kwargs):
        super(YahooFinancePriceScheduler,self).__init__()
        self._input_queue = input_queue
        temp_queue = output_queue
        if type(temp_queue) != list:
            temp_queue = [temp_queue]
        self._output_queue = temp_queue
        self.start()

    def run(self):
        
        while True:
            try:
                val = self._input_queue.get(timeout=10)
            except Empty:
                print("No more items in the queue, exiting YahooFinancePriceScheduler thread.")
                break
            if val == "DONE":
                for output_queue in self._output_queue:
                    output_queue.put("DONE")
                break
            YahooFinancePriceworker = YahooFinanceWorker(val)
            price = YahooFinancePriceworker.get_price()
            for output_queue in self._output_queue:
                output_queue.put((val, price, time.time()))
            # if price is None:
            #     continue
            # if self._output_queue is not None:
            #     output_values = (val, price, time.time())
            #     self._output_queue.put(output_values)
            # print(price)
            time.sleep(random.random())


class YahooFinanceWorker():
    def __init__(self, symbol ,**kwargs):
        self._symbol = symbol
        base_url = "https://query1.finance.yahoo.com/v8/finance/chart"
        self._url = f"{base_url}/{self._symbol}"

    def get_price(self):
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        try:
            r = requests.get(self._url, headers=headers, timeout=10)
            if not r.text.strip():
                print(f"Empty response for {self._symbol}")
                return None
            data = r.json()
            result = data.get('chart', {}).get('result')
            if not result:
                print(f"No result for {self._symbol}")
                return None
            return result[0]['meta'].get('regularMarketPrice')
        except Exception as e:
            print(f"Error fetching {self._symbol}: {e}")
            return None