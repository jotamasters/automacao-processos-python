import argparse
import json
import time
import logging
import shutil
from pathlib import Path

from src.processor import process_event
from src.utils import setup_logger, read_json, write_json, move_file

INBOX = Path("inbox")
OUTBOX = Path("outbox")
PROCESSED = Path("processed")

logger = setup_logger()

def run_once():

    start_time = time.time()
    processed_count = 0

    logger.info("=== INÍCIO DA EXECUÇÃO ===")

    for file in INBOX.glob("*.json"):

        try:
            logger.info(f"Processando arquivo: {file.name}")

            with open(file, "r", encoding="utf-8") as f:
                event = json.load(f)

            result = process_event(event)

            output = {
                "id_evento": event.get("id"),
                "tipo": event.get("tipo"),
                "status": "sucesso",
                "mensagem": "Processado com sucesso",
                "resultado": result
            }

            out_file = OUTBOX / file.name

            with open(out_file, "w", encoding="utf-8") as f:
                json.dump(output, f, ensure_ascii=False, indent=2)

            shutil.move(str(file), PROCESSED / file.name)

            processed_count += 1

            logger.info(f"Evento {event.get('id')} processado com sucesso")

        except Exception as e:

            logger.error(
                f"Erro ao processar arquivo {file.name}: {str(e)}",
                exc_info=True
            )

    total_time = round(time.time() - start_time, 2)

    logger.info(f"Total processado: {processed_count}")
    logger.info(f"Tempo total: {total_time}s")
    logger.info("=== FIM DA EXECUÇÃO ===")


def run_daemon(interval):

    while True:

        run_once()

        time.sleep(interval)


def run_healthcheck():

    folders = ["inbox", "outbox", "processed", "logs"]

    for folder in folders:

        if Path(folder).exists():
            print(f"{folder} OK")
        else:
            print(f"{folder} não existe")


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "command",
        choices=["run-once", "run-daemon", "run-healthcheck"]
    )

    parser.add_argument("--interval", type=int, default=10)

    args = parser.parse_args()

    if args.command == "run-once":
        run_once()

    elif args.command == "run-daemon":
        run_daemon(args.interval)

    elif args.command == "run-healthcheck":
        run_healthcheck()


if __name__ == "__main__":
    main()