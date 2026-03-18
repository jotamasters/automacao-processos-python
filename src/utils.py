import json
import logging
import shutil
from pathlib import Path
from datetime import datetime
import random


OUTBOX = "outbox"

LOG_PATH = Path("logs")
LOG_PATH.mkdir(exist_ok=True)
LOG_FILE = LOG_PATH / "automation.log"


def setup_logger():

    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8"
    )

    return logging.getLogger("automation")

def read_json(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def move_file(src, dst_folder):
    Path(dst_folder).mkdir(exist_ok=True)
    dst = Path(dst_folder) / Path(src).name
    shutil.move(src, dst)


def generate_protocol():
    return f"{datetime.now().strftime('%Y%m%d%H%M%S')}"



def generate_account_id():
    """
    Gera conta_id sequencial com 9 dígitos baseado no último existente no outbox
    """

    max_id = 0

    for file in Path(OUTBOX).glob("*.json"):

        try:
            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)

            resultado = data.get("resultado", {})
            conta_id = resultado.get("id_conta")

            if conta_id and conta_id.isdigit():
                max_id = max(max_id, int(conta_id))

        except Exception:
            continue  # ignora arquivos inválidos

    novo_id = max_id + 1

    return str(novo_id).zfill(9)
