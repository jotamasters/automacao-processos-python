from pathlib import Path
from datetime import datetime
import json

from src.validators import (
    validate_create_account,
    validate_cep,
    validate_account_id
)
from src.utils import generate_protocol, generate_account_id

OUTBOX = "outbox"


def process_event(event):

    event_type = event["tipo"]
    payload = event["payload"]

    # =========================
    # CRIAR CONTA
    # =========================
    if event_type == "criar_conta":

        validate_create_account(payload)

        conta_id = generate_account_id()
        protocolo = generate_protocol()

        return {
            "id_conta": conta_id,
            "protocolo": protocolo,
            "nome": payload.get("nome"),
            "cpf": payload.get("cpf"),
            "cep": payload.get("cep"),
            "status": "criada"
        }

    # =========================
    # ATUALIZAR ENDEREÇO
    # =========================
    elif event_type == "atualizar_endereco":

        conta_id = payload.get("conta_id")
        cep = payload.get("cep")

        validate_account_id(conta_id)
        validate_cep(cep)

        estado_atual = None

        for file in sorted(Path(OUTBOX).glob("*.json"), reverse=True):

            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)

            resultado = data.get("resultado", {})

            if resultado.get("id_conta") == conta_id:
                estado_atual = resultado
                break

        if not estado_atual:
            raise ValueError(f"Conta {conta_id} não encontrada")

        return {
            "id_conta": conta_id,
            "nome": estado_atual.get("nome"),
            "cpf": estado_atual.get("cpf"),
            "cep": cep,
            "status": "endereco_atualizado"
        }

    # =========================
    # GERAR RELATÓRIO
    # =========================
    elif event_type == "gerar_relatorio":
        
        contas = {}

    # percorre todos os eventos do outbox
    for file in Path(OUTBOX).glob("*.json"):

        try:
            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)

            resultado = data.get("resultado", {})
            conta_id = resultado.get("id_conta")

            if not conta_id:
                continue

            # sobrescreve -> mantém sempre o último evento encontrado
            contas[conta_id] = resultado

        except Exception:
            continue  # ignora arquivos inválidos

    filename = f"relatorio.csv"
    path = Path(OUTBOX) / filename

    with open(path, "w", encoding="utf-8") as f:

        # cabeçalho
        f.write("id_conta;nome;cpf;cep\n")

        for conta in contas.values():

            linha = (
                f"{conta.get('id_conta')};"
                f"{conta.get('nome')};"
                f"{conta.get('cpf')};"
                f"{conta.get('cep')}"
            )

            f.write(linha + "\n")

    return {
        "arquivo": filename,
        "total_contas": len(contas)
    }