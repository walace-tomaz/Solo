def entrada():
    # Ask the user for the weekly credits
    Cs = int(input("Digite a quantidade de créditos semanais: [4] ") or "4")
    return Cs


def calculo(Cs):
    Semestre = 16  # weeks in a semester
    CreditosSemestrais = Cs * Semestre

    # Maximum allowed absences = 25% of total credits (75% attendance required)
    # minimum credits to attend
    FrequenciaMinima = int(CreditosSemestrais * 0.75)
    FrequenciaMaxima = CreditosSemestrais - FrequenciaMinima  # maximum credits allowed to miss

    return FrequenciaMinima, FrequenciaMaxima, CreditosSemestrais


def saida(FrequenciaMinima, FrequenciaMaxima, CreditosSemestrais):
    print(f"Você tem {CreditosSemestrais} créditos no semestre.")
    print(
        f"Você precisa cumprir no mínimo {FrequenciaMinima} créditos para não reprovar por falta.")
    print(
        f"Isto significa que pode faltar no máximo {FrequenciaMaxima} créditos.")


# Main program flow
Cs = entrada()
FrequenciaMinima, FrequenciaMaxima, CreditosSemestrais = calculo(Cs)
saida(FrequenciaMinima, FrequenciaMaxima, CreditosSemestrais)

from math import pi
def area_circulo(raio):
    return pi * raio ** 2   
    