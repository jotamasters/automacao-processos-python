import re


def validate_create_account(payload):

    if "nome" not in payload or not payload["nome"]:
        raise ValueError("Nome é obrigatório")

    if "cpf" not in payload:
        raise ValueError("CPF é obrigatório")

    validate_cpf(payload["cpf"])


def validate_cpf(cpf):

    cpf = re.sub(r"\D", "", cpf)

    if len(cpf) != 11:
        raise ValueError("CPF inválido")

    if cpf == cpf[0] * 11:
        raise ValueError("CPF inválido")

    def calc_digit(cpf, factor):
        total = sum(int(d) * f for d, f in zip(cpf, range(factor, 1, -1)))
        digit = (total * 10) % 11
        return digit if digit < 10 else 0

    if calc_digit(cpf[:9], 10) != int(cpf[9]):
        raise ValueError("CPF inválido")

    if calc_digit(cpf[:10], 11) != int(cpf[10]):
        raise ValueError("CPF inválido")

    return True


def validate_cep(cep):

    cep = re.sub(r"\D", "", cep)

    if len(cep) != 8:
        raise ValueError("CEP inválido")

    return True


def validate_account_id(conta_id):

    if not conta_id or not conta_id.isdigit() or len(conta_id) != 9:
        raise ValueError("conta_id deve conter 9 dígitos numéricos")

    return True