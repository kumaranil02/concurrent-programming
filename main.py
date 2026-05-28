import time
import os
from multiprocessing import Queue

from workers.wikiworker import WikiWorker
from workers.YahooFinanceWorkers import YahooFinancePriceScheduler
from workers.PostgresWorker import PostgresMasterScheduler


def run_direct():
    """Direct mode: manually wire up queues and workers."""
    symbol_queue = Queue()
    postgres_queue = Queue()
    calculate_start_time = time.time()

    num_yahoo_workers = 10
    yahoo_threads = [YahooFinancePriceScheduler(symbol_queue, output_queue=postgres_queue)
                     for _ in range(num_yahoo_workers)]

    num_postgres_workers = 10
    postgres_threads = [PostgresMasterScheduler(postgres_queue)
                        for _ in range(num_postgres_workers)]

    wikiWorker = WikiWorker()
    for symbol in wikiWorker.get_sp_500_companies():
        symbol_queue.put(symbol)

    for _ in yahoo_threads:
        symbol_queue.put("DONE")

    for t in yahoo_threads:
        t.join()

    for _ in postgres_threads:
        postgres_queue.put("DONE")

    for t in postgres_threads:
        t.join()

    print(f"Total time took: {time.time() - calculate_start_time:.2f} seconds")


def run_pipeline():
    """YAML pipeline mode: driven by pipelines/wiki_yahoo_scraper_pipeline.yaml"""
    from yaml_reader import YamlPipelineExecutor
    pipeline_location = os.environ.get('PIPELINE_LOCATION', 'pipelines/wiki_yahoo_scraper_pipeline.yaml')
    start = time.time()
    executor = YamlPipelineExecutor(pipeline_location=pipeline_location)
    executor.start()
    executor.join()
    print(f"Pipeline finished in: {round(time.time() - start, 1)}s")


if __name__ == "__main__":
    mode = os.environ.get('RUN_MODE', 'direct')  # set RUN_MODE=pipeline to use YAML pipeline
    if mode == 'pipeline':
        run_pipeline()
    else:
        run_direct()
