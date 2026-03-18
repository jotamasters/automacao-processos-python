# Automação de Processamento de Eventos

## Descrição

Este projeto implementa uma automação em Python para processamento de eventos simulando uma fila de mensagens baseada em arquivos JSON.

A aplicação lê eventos de uma pasta `inbox/`, processa cada evento de acordo com regras de negócio definidas e gera respostas estruturadas na pasta `outbox/`. Após o processamento, os eventos são movidos para `processed/`.


# Estrutura do Projeto

```
c:/automation/
│
├── src/
│   ├── cli.py
│   ├── processor.py
│   ├── validators.py
│   ├── utils.py
│   └── __init__.py
│
├── inbox/
├── outbox/
├── processed/
├── logs/
│   ├── automation.log
│
├── tests/
│   ├── test_processor.py
│   └── test_validators.py
│
├── venv
├── pytests.ini
├── requirements.txt
└── README.md
```

---

# Tipos de Eventos

Cada arquivo JSON na pasta `inbox/` representa um evento.

Formato:

```json
{
"id": "uuid",
"tipo": "criar_conta | atualizar_endereco | gerar_relatorio",
"payload": {}
}
```

---

# Regras de Negócio

## criar_conta

Valida os campos obrigatórios e gera um protocolo.

Campos esperados:

```
nome
cpf
cep
```

Exemplo:

```json
{
"id": "1",
"tipo": "criar_conta",
"payload": {
"nome": "Maria Silva",
"cpf": "52998224725",
"cep": "74000-000"
}
}
```

---

## atualizar_endereco

Valida o CEP informado.

Campos esperados:

```
cep
```

Exemplo:

```json
{
"id": "3",
"tipo": "atualizar_endereco",
"payload": {
"cep": "74692-156"
}
}
```

---

## gerar_relatorio

Gera um relatório consolidado com todos os eventos processados.

O relatório é salvo em `outbox/` no formato:

```
CSV separado por ;
```

Exemplo:

```
id_evento;tipo_evento;nome;cpf;cep;data_processamento
1;criar_conta;Maria Silva;52998224725;;2026-03-16
2;atualizar_endereco;;;74000-000;2026-03-16
```

---

# Instalação

Requisitos:

* Python 3.10+

Instalar dependências:
```
pip install -r requirements.txt
```

---

# Como Executar

Executar uma varredura única na fila:
```
python -m src.cli run-once
```

Executar continuamente (modo daemon) com tempo configurável (no exemplo abaixo, intervalo de 10 segundos na varredura):
```
python -m src.cli run-daemon --interval 10
```

Executar verificação de saúde do sistema:
```
python -m src.cli run-healthcheck
```

---

# Fluxo da Automação

1. Eventos são colocados na pasta `inbox/`
2. A automação lê os arquivos JSON
3. Cada evento é processado conforme seu tipo
4. A resposta é salva em `outbox/`
5. O evento original é movido para `processed/`
6. Logs são registrados em `logs/automation.log`

---

# Logging

A automação registra:

* início da execução
* eventos processados
* erros e exceções
* métricas básicas

Arquivo de log:

```
logs/automation.log
```

---

# Testes

Executar os testes unitários:

```
python -m pytest -v
```

Os testes validam:

* CPF válido (com cálculo de dígitos verificadores)
* CEP com 8 dígitos
* conta_id com 9 dígitos numéricos
* Campos obrigatórios

---

# Decisões Técnicas

Algumas decisões adotadas no projeto:

* Uso de arquivos JSON para simular uma fila de mensagens
* Separação de responsabilidades em módulos (`validators`, `processor`, `utils`)
* CLI baseada em argumentos de linha de comando
* Logs estruturados para facilitar monitoramento
* Relatório gerado em formato CSV com separador `;` para facilitar integração com Excel e ferramentas de BI

---

# Limitações

* A fila é simulada por arquivos locais
* Não há persistência em banco de dados
* As regras de negócio são simplificadas para fins de demonstração

---

# Possíveis Melhorias

* Integração com APIs externas
* Persistência em banco de dados
* Dashboard de monitoramento
* Notificações em caso de falha

---

# Autor

José Gonçalves da Silva Junior.
Projeto desenvolvido como teste técnico.