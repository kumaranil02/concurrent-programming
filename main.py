import time
from workers.wikiworker import WikiWorker
from workers.YahooFinanceWorkers import YahooFinancePriceScheduler
from multiprocessing import Queue

from workers.PostgressWorker import PostgressMasterScheduler



def main():

    symbol_queue = Queue()
    postgress_queue = Queue()

    calculate_start_time = time.time()

    wikiWorker = WikiWorker()

    yahoo_finance_price_scheduler_threads = []
    num_yahoo_finance_price_scheduler_threads = 10

    for i in range(num_yahoo_finance_price_scheduler_threads):
        YahooFinancePriceScheduler_ = YahooFinancePriceScheduler(symbol_queue,output_queue=postgress_queue)
        yahoo_finance_price_scheduler_threads.append(YahooFinancePriceScheduler_)
    
    
    postgress_scheduler_threads = []
    num_postgress_scheduler_threads = 10

    for i in range(num_postgress_scheduler_threads):
        PostgressMasterScheduler_ = PostgressMasterScheduler(postgress_queue)
        postgress_scheduler_threads.append(PostgressMasterScheduler_)

    symbol_counter = 0
    for symbol in wikiWorker.get_sp_500_companies():
        symbol_queue.put(symbol)
        symbol_counter += 1
        if symbol_counter > 200:
            break
    
    for i in range(len(yahoo_finance_price_scheduler_threads)):
        symbol_queue.put("DONE")

    
    for i in range(len(yahoo_finance_price_scheduler_threads)):
        yahoo_finance_price_scheduler_threads[i].join()

    for i in range(len(postgress_scheduler_threads)):
        postgress_queue.put("DONE")

    for i in range(len(postgress_scheduler_threads)):
        postgress_scheduler_threads[i].join()

    print(f"total time took : {time.time() - calculate_start_time:.2f} seconds")


if __name__ == "__main__":
    main()
    