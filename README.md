# Boleto Validator API

Microserviço para validação de boletos bancários.

## Tecnologias
- Python 3.11
- FastAPI
- Docker
- Pytest

## Rodar localmente
pip install -r requirements.txt
uvicorn src.main:app --reload

## Documentação
http://localhost:8000/docs

## Endpoint

POST /validate-boleto

{
 "boleto": "23793381286006857833007000000012345678901234"
}