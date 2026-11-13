
import config
import financeiro as fin
from config import CAPACIDADE_MAXIMA, TARIFA_HORA


def calcular_taxa_ocupacao(ocupadas):
    return ocupadas / CAPACIDADE_MAXIMA * 100

# controle das vagas RF03
def mostrar_vagas(ocupadas):
    disponiveis = CAPACIDADE_MAXIMA - ocupadas
    taxa = calcular_taxa_ocupacao(ocupadas)
    print("\n======= CONTROLE DE VAGAS =======")
    print("Capacidade total :", CAPACIDADE_MAXIMA)
    print("Vagas ocupadas   :", ocupadas)
    print("Vagas disponíveis:", disponiveis)
    print(f"Taxa de ocupação : {taxa:.0f}%")
    print("=================================")


def mostrar_relatorio(entradas, saidas, ocupadas, faturamento):
    # relatório de movimentações RF05
    print("\n====== RELATORIO SMARTPARK ======")
    print("Total de entradas  :", entradas)
    print("Total de saídas    :", saidas)
    print("Veículos estacionados:", ocupadas)
    print("Vagas disponíveis  :", CAPACIDADE_MAXIMA - ocupadas)
    print("Faturamento        :", fin.formatar_moeda(faturamento))
    print("=================================")


def mostrar_tabela_precos():
    # tabela de preços RF06
    print("\n======= TABELA DE PREÇOS =======")
    print("Tarifa por hora:", fin.formatar_moeda(TARIFA_HORA))
    print("Funcionamento  :", f"{config.HORA_ABERTURA:02d}h às {config.HORA_FECHAMENTO:02d}h")
    print("--------------------------------")
    for horas in range(1, 6):
        print(f"{horas}h -> {fin.formatar_moeda(fin.calcular_valor(horas))}")
    print("================================")


def mostrar_resumo_final(entradas, saidas, faturamento):
    # resumo ao encerrar RF07
    print("\n======= RESUMO FINAL =======")
    print("Total de entradas:", entradas)
    print("Total de saídas  :", saidas)
    print("Faturamento      :", fin.formatar_moeda(faturamento))
    print("============================")
