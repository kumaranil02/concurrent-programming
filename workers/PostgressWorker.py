import threading
from sqlalchemy import create_engine
from sqlalchemy import text
import os
from dotenv import load_dotenv
load_dotenv()
from datetime import datetime
from  queue import Empty

class PostgressMasterScheduler(threading.Thread):
    def __init__(self, input_queue ,**kwargs):
        super(PostgressMasterScheduler,self).__init__()
        self._input_queue = input_queue
        self.start()

    def run(self):
        
        while True:
            try:
                val = self._input_queue.get(timeout=10)
            except Empty:
                print("No more items in the queue, exiting PostgressMasterScheduler thread.")
                break
            if val == "DONE":
                break
            PostgressWorker_ = PostgressWorker(val[0], val[1], val[2])
            PostgressWorker_.insert_into_db()

class PostgressWorker():
    def __init__(self, symbol , price , extracted_time,**kwargs):
        self._symbol = symbol
        self._price = price
        self._extracted_time = datetime.fromtimestamp(extracted_time)

        self._PG_USER = os.environ.get("PG_USER") or ''
        self._PG_PASSWORD = os.environ.get("PG_PASSWORD") or ''
        self._PG_HOST = os.environ.get("PG_HOST") or 'localhost'
        self._PG_PORT = os.environ.get("PG_PORT") or '5432'
        self._PG_DB = os.environ.get("PG_DB") or 'postgres'

        self._engine = create_engine(f"postgresql://{self._PG_USER}:{self._PG_PASSWORD}@{self._PG_HOST}:{self._PG_PORT}/{self._PG_DB}")

    def _create_insert_query(self):
        SQL = """INSERT INTO prices (symbol, price, extracted_time) VALUES
        (:symbol, :price, :extracted_time)"""
        return SQL
    def insert_into_db(self):
        insert_query = self._create_insert_query()
        with self._engine.connect() as connection:
            connection.execute(text(insert_query), {
                "symbol": self._symbol,
                "price": self._price,
                "extracted_time": self._extracted_time
            })
            connection.commit()