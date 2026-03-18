import pytest

from src.validators import validate_cpf, validate_cep


# -------------------------
# Testes de validação de CEP
# -------------------------

def test_valid_cep():

    # CEP válido
    validate_cep("74000-000")
    validate_cep("74000000")


def test_invalid_cep():

    # CEP inválido
    with pytest.raises(ValueError):
        validate_cep("123")

    with pytest.raises(ValueError):
        validate_cep("abcdefg")


# -------------------------
# Testes de validação de CPF
# -------------------------

def test_valid_cpf():

    # CPF válido conhecido
    validate_cpf("52998224725")


def test_invalid_cpf():

    # CPF com sequência inválida
    with pytest.raises(ValueError):
        validate_cpf("11111111111")

    # CPF com tamanho errado
    with pytest.raises(ValueError):
        validate_cpf("123456")

    # CPF com dígito verificador incorreto
    with pytest.raises(ValueError):
        validate_cpf("52998224724")