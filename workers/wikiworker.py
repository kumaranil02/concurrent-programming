import requests
from bs4 import BeautifulSoup

class WikiWorker:
    def __init__(self):
        self._url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"

    def _extract_company_symbols(self,page_html):
        soup = BeautifulSoup(page_html, 'lxml')
        table = soup.find(id='constituents')
        symbols = []
        for row in table.find_all('tr')[1:]:
            cells = row.find_all('td')
            if len(cells) > 0:
                symbol = cells[0].text.strip()
                yield symbol

    def get_sp_500_companies(self):
        headers = {
        "User-Agent": "Mozilla/5.0"
    }

        response = requests.get(self._url, headers=headers)
        if response.status_code != 200:
            raise Exception(f"Failed to fetch data from {self._url}")
        yield from self._extract_company_symbols(response.text)