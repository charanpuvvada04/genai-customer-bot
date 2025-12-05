# main.py
import argparse
from updater import AutoUpdater
from chatbot import chat_with_rag


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True, choices=["ingest_once", "ingest_scheduler", "chat"])
    parser.add_argument("--interval", type=int, default=1)
    parser.add_argument("--question", type=str)

    args = parser.parse_args()

    if args.mode == "ingest_once":
        updater = AutoUpdater()
        updater.ingest()

    elif args.mode == "ingest_scheduler":
        updater = AutoUpdater()
        updater.run_scheduler(interval_minutes=args.interval)

    elif args.mode == "chat":
        if not args.question:
            print("Please pass --question 'your question'")
            return
        print(chat_with_rag(args.question))


if __name__ == "__main__":
    main()