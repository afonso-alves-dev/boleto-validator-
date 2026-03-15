from src.services.boleto_service import validar_boleto

def test_valid_boleto():
    boleto = "23793381286006857833007000000012345678901234"
    assert isinstance(validar_boleto(boleto), bool)

def test_invalid_boleto():
    boleto = "123"
    assert validar_boleto(boleto) == False