def modulo10(numero):
    soma = 0
    peso = 2

    for n in reversed(numero):
        calc = int(n) * peso

        if calc > 9:
            calc = sum(map(int, str(calc)))

        soma += calc
        peso = 1 if peso == 2 else 2

    resto = soma % 10
    return 0 if resto == 0 else 10 - resto