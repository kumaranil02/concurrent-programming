import threading
import requests
from bs4 import BeautifulSoup


class WikiWorkerMasterScheduler(threading.Thread):
    """YAML pipeline compatible scheduler - reads URLs from input_values and pushes symbols to output queues."""
    def __init__(self, output_queue, **kwargs):
        if 'input_queue' in kwargs:
            kwargs.pop('input_queue')
        self._input_values = kwargs.pop('input_values')
        temp_queue = output_queue
        if type(temp_queue) != list:
            temp_queue = [temp_queue]
        self._output_queues = temp_queue
        super(WikiWorkerMasterScheduler, self).__init__(**kwargs)
        self.start()

    def run(self):
        for url in self._input_values:
            worker = WikiWorker(url)
            for symbol in worker.get_sp_500_companies():
                for q in self._output_queues:
                    q.put(symbol)


class WikiWorker:
    def __init__(self, url=None):
        self._url = url or "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"

    @staticmethod
    def _extract_company_symbols(page_html):
        soup = BeautifulSoup(page_html, 'lxml')
        table = soup.find(id='constituents')
        for row in table.find_all('tr')[1:]:
            cells = row.find_all('td')
            if cells:
                yield cells[0].text.strip()

    def get_sp_500_companies(self):
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(self._url, headers=headers)
        if response.status_code != 200:
            raise Exception(f"Failed to fetch data from {self._url}")
        yield from self._extract_company_symbols(response.text)
