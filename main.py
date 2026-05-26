import time
from workers.wikiworker import WikiWorker
from workers.YahooFinanceWorkers import YahooFinancePriceScheduler
from multiprocessing import Queue



def main():

    symbol_queue = Queue()

    calculate_start_time = time.time()

    wikiWorker = WikiWorker()

    yahoo_finance_price_scheduler_threads = []
    num_yahoo_finance_price_scheduler_threads = 200

    for i in range(num_yahoo_finance_price_scheduler_threads):
        YahooFinancePriceScheduler_ = YahooFinancePriceScheduler(symbol_queue)
        yahoo_finance_price_scheduler_threads.append(YahooFinancePriceScheduler_)


    for symbol in wikiWorker.get_sp_500_companies():
        symbol_queue.put(symbol)
    
    for i in range(len(yahoo_finance_price_scheduler_threads)):
        symbol_queue.put("DONE")

    
    for i in range(len(yahoo_finance_price_scheduler_threads)):
        yahoo_finance_price_scheduler_threads[i].join()

    print(symbol_queue.qsize())
    print(symbol_queue.get())

    print(f"calculating time took : {time.time() - calculate_start_time:.2f} seconds")


if __name__ == "__main__":
    main()
    