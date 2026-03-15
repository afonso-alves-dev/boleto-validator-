from pydantic import BaseModel

class BoletoRequest(BaseModel):
    boleto: str