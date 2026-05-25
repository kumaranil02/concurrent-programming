import time
from workers.sleepworkers import sleepWorker
from workers.SquaredSumWorkers import SquaredSumWorker

from workers.wikiworker import WikiWorker
from workers.YahooFinanceWorkers import YahooFinanceWorker



def main():
    calculate_start_time = time.time()

    wikiWorker = WikiWorker()
    current_threads = []
    for symbol in wikiWorker.get_sp_500_companies():
       print(f"fetching price for {symbol}")
       YahooFinanceWorker_ =  YahooFinanceWorker(symbol)
       current_threads.append(YahooFinanceWorker_)

    for i in range(len(current_threads)):
        current_threads[i].join()

    print(f"calculating time took : {time.time() - calculate_start_time:.2f} seconds")


if __name__ == "__main__":
    main()
    