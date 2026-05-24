import time
from workers.sleepworkers import sleepWorker
from workers.SquaredSumWorkers import SquaredSumWorker


def main():
    calculate_start_time = time.time()

    current_threads = []
    for i in range(5):
        squaredSumWorker = SquaredSumWorker((i + 1)*1000000)
        current_threads.append(squaredSumWorker)
    for i in range(len(current_threads)):
        current_threads[i].join()

    print(f"calculating sum of squares took : {time.time() - calculate_start_time:.2f} seconds")

    sleep_start_time = time.time()

    for i in range(1,6):
        sleepWorker_ = sleepWorker(i)
        current_threads.append(sleepWorker_)

    for i in range(len(current_threads)):
        current_threads[i].join()

    print(f"sleeping took : {time.time() - sleep_start_time:.2f} seconds")

if __name__ == "__main__":
    main()
    