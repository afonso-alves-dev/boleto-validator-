from fastapi import APIRouter
from src.services.boleto_service import validar_boleto
from src.models.boleto_model import BoletoRequest

router = APIRouter()

@router.post("/validate-boleto")
def validate_boleto(data: BoletoRequest):
    valid = validar_boleto(data.boleto)
    return {
        "boleto": data.boleto,
        "valid": valid
    }