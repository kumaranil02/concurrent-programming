import threading
from bs4 import BeautifulSoup
from lxml import html
import requests

class YahooFinanceWorker(threading.Thread):
    def __init__(self, symbol ,**kwargs):
        super(YahooFinanceWorker,self).__init__()
        self._symbol = symbol
        base_url = "https://query1.finance.yahoo.com/v8/finance/chart"
        self._url = f"{base_url}/{self._symbol}"
        self.start()

    def run(self):
        
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        r = requests.get(self._url, headers=headers)
    
        data = r.json()

        price = data['chart']['result'][0]['meta']['regularMarketPrice']
        print(price)