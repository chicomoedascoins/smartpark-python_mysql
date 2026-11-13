
import config as cfg
import financeiro as fin


def ler_horas():
    while True:
        try:
            horas = int(input("Quantas horas o veículo permaneceu? "))
        except ValueError:
            print("Erro: digite apenas números inteiros (ex.: 2).")
        else:
            if horas <= 0:
                print("Erro: a permanência deve ser maior que zero.")
            else:
                return horas
        finally:
            pass


def registrar_entrada(ocupadas):
    if ocupadas >= cfg.CAPACIDADE_MAXIMA:
        print("\nEstacionamento lotado! Entrada não permitida.")
        return ocupadas

    ocupadas = ocupadas + 1
    disponiveis = cfg.CAPACIDADE_MAXIMA - ocupadas
    print("\nEntrada registrada com sucesso!")
    print("Vagas disponíveis:", disponiveis)
    return ocupadas


def registrar_saida(ocupadas):
    if ocupadas <= 0:
        print("\nNão há veículos estacionados. Saída não permitida.")
        return 0
    return ler_horas()


def liberar_vaga(ocupadas):
    if ocupadas > 0:
        return ocupadas - 1
    return 0


def emitir_comprovante(horas, valor):
    print("\n------- COMPROVANTE -------")
    print("Permanência :", str(horas) + "h")
    print("Tarifa/hora :", fin.formatar_moeda(cfg.TARIFA_HORA))
    print("Total pago  :", fin.formatar_moeda(valor))
    print("---------------------------")