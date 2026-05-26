import threading
from bs4 import BeautifulSoup
from lxml import html
import requests
import random
import time



class YahooFinancePriceScheduler(threading.Thread):
    def __init__(self, input_queue ,**kwargs):
        super(YahooFinancePriceScheduler,self).__init__()
        self._input_queue = input_queue
        self.start()

    def run(self):
        
        while True:
            val = self._input_queue.get()
            if val == "DONE":
                break
            YahooFinancePriceworker = YahooFinanceWorker(val)
            price = YahooFinancePriceworker.get_price()
            print(price)
            time.sleep(random.random())


class YahooFinanceWorker():
    def __init__(self, symbol ,**kwargs):
        self._symbol = symbol
        base_url = "https://query1.finance.yahoo.com/v8/finance/chart"
        self._url = f"{base_url}/{self._symbol}"

    def get_price(self):
        
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        r = requests.get(self._url, headers=headers)
    
        data = r.json()

        price = data['chart']['result'][0]['meta']['regularMarketPrice']
        return price