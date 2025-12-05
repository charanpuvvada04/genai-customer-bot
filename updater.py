# updater.py

import os
import time
from apscheduler.schedulers.background import BackgroundScheduler
from embedder import Embedder
from vector_store import VectorStore


DATA_FOLDER = "data"   # folder containing PDFs / text files


class AutoUpdater:
    def __init__(self, interval_minutes=60):
        self.interval = interval_minutes
        self.scheduler = BackgroundScheduler()
        self.embedder = Embedder()
        self.vs = VectorStore()

    def read_all_files(self):
        """
        Read all .txt files from the data folder.
        """
        docs = []
        metadatas = []

        if not os.path.exists(DATA_FOLDER):
            os.makedirs(DATA_FOLDER)

        for filename in os.listdir(DATA_FOLDER):
            filepath = os.path.join(DATA_FOLDER, filename)
            if filename.endswith(".txt"):
                with open(filepath, "r", encoding="utf-8") as f:
                    text = f.read()

                docs.append(text)
                metadatas.append({"source": filename})

        return docs, metadatas

    def ingest_once(self):
        """
        Read files → embed → store in vector DB
        """
        docs, metadatas = self.read_all_files()

        if not docs:
            print("Ingested total chunks: 0")
            return

        embeddings = self.embedder.embed(docs)
        self.vs.upsert_documents(
            documents=docs,
            metadatas=metadatas,
            embeddings=embeddings
        )

        print(f"Ingested total chunks: {len(docs)}")

    def start_scheduler(self):
        """
        Run ingestion every X minutes automatically.
        """
        self.scheduler.add_job(self.ingest_once, "interval", minutes=self.interval)
        self.scheduler.start()

        print(f"AutoUpdater running every {self.interval} minutes... (Press Ctrl+C to stop)")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.scheduler.shutdown()
            print("Stopped AutoUpdater.")