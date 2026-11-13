
from config import TARIFA_HORA, PERMANENCIA_MINIMA


def formatar_moeda(valor):
    texto = f"{float(valor):.2f}"
    return "R$ " + texto.replace(".", ",")


def calcular_valor(horas):
    if horas < PERMANENCIA_MINIMA:
        horas = PERMANENCIA_MINIMA
    return horas * TARIFA_HORA


def acrescentar_faturamento(faturamento, valor):
    return faturamento + valor


def calcular_media(faturamento, saidas):
    if saidas == 0:
        return 0.00
    return faturamento / saidas


def consultar_faturamento(faturamento, saidas):
    media = calcular_media(faturamento, saidas)
    print("\n======= FATURAMENTO =======")
    print("Total arrecadado :", formatar_moeda(faturamento))
    print("Saídas registradas:", saidas)
    print("Valor médio/saída :", formatar_moeda(media))
    print("===========================")