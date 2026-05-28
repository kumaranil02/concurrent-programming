from workers.wikiworker import WikiWorker
from workers.YahooFinanceWorkers import YahooFinancePriceScheduler
from multiprocessing import Queue

symbol_queue = Queue()
out_queue = Queue()

workers = [YahooFinancePriceScheduler(symbol_queue, output_queue=out_queue) for _ in range(3)]

wiki = WikiWorker()
count = 0
for symbol in wiki.get_sp_500_companies():
    symbol_queue.put(symbol)
    count += 1
    if count == 5:
        break

for _ in workers:
    symbol_queue.put("DONE")

for w in workers:
    w.join()

results = []
while not out_queue.empty():
    results.append(out_queue.get())

print(f"Fetched {len(results)} prices:")
for r in results:
    print(f"  {r[0]}: {r[1]}")

print("Test PASSED" if results else "WARNING: No results fetched")
