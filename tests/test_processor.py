from src.processor import process_event

def test_create_account():

    event = {
        "id": "1",
        "tipo": "criar_conta",
        "payload": {
            "nome": "Emily",
            "cpf": "00800207122",
            "cep": "74000-000"            
        }
    }

    result = process_event(event)

    assert result["status"] == "criada"
    assert len(result["id_conta"]) == 9



    