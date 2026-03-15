from src.validators.boleto_validator import modulo10

def validar_boleto(boleto: str) -> bool:

    if not boleto.isdigit():
        return False

    if len(boleto) not in [47, 48]:
        return False

    campo = boleto[:9]
    digito = int(boleto[9])

    return modulo10(campo) == digito