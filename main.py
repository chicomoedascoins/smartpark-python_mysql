
import config
import movimentacao as mov
import financeiro as fin
import relatorios as rel
import banco as db


def exibir_menu():
    print("\n" + "=" * 38)
    print("            SMARTPARK ")
    print("=" * 38)
    print("1 - Registrar entrada de veículo")
    print("2 - Registrar saída de veículo")
    print("3 - Consultar vagas disponíveis")
    print("4 - Consultar faturamento")
    print("5 - Relatório de movimentações")
    print("6 - Consultar tabela de preços")
    print("7 - Histórico salvo no banco")
    print("8 - Zerar dados do banco")
    print("0 - Encerrar sistema")
    print("=" * 38)


def ler_opcao():
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("\n opção inválida! Digite apenas números.")
        opcao = -1
    return opcao


def confirmar(pergunta):
    resposta = input(pergunta + " (s/n): ").strip().lower()
    return resposta == "s"


def main():
    # Carrega do MySQL os contadores salvos na última execução (SELECT)
    estado = db.carregar_estado()
    if estado is None:
        print("\nNão foi possível conectar ao MySQL.")
        print("Verifique se o servidor está ligado e os dados em config.py.")
        return

    ocupadas, entradas, saidas, faturamento = estado
    print("\nDados carregados do banco com sucesso!")

    executando = True
    while executando:
        exibir_menu()
        opcao = ler_opcao()

        match opcao:
            case 1:
                nova_ocupacao = mov.registrar_entrada(ocupadas)
                if nova_ocupacao > ocupadas:
                    entradas += 1
                    # Grava a entrada no banco (UPDATE + INSERT)
                    db.salvar_estado(nova_ocupacao, entradas, saidas, faturamento)
                    db.registrar_movimentacao("ENTRADA")
                ocupadas = nova_ocupacao
            case 2:
                horas = mov.registrar_saida(ocupadas)
                if horas > 0 and ocupadas > 0:
                    valor = fin.calcular_valor(horas)
                    ocupadas = mov.liberar_vaga(ocupadas)
                    saidas += 1
                    faturamento = fin.acrescentar_faturamento(faturamento, valor)
                    mov.emitir_comprovante(horas, valor)
                    # Grava a saída no banco (UPDATE + INSERT)
                    db.salvar_estado(ocupadas, entradas, saidas, faturamento)
                    db.registrar_movimentacao("SAIDA", horas, valor)
            case 3:
                rel.mostrar_vagas(ocupadas)
            case 4:
                fin.consultar_faturamento(faturamento, saidas)
            case 5:
                rel.mostrar_relatorio(entradas, saidas, ocupadas, faturamento)
            case 6:
                rel.mostrar_tabela_precos()
            case 7:
                # Lista as últimas movimentações gravadas (SELECT)
                db.listar_movimentacoes()
            case 8:
                # Apaga o histórico e zera os contadores (DELETE)
                if confirmar("Tem certeza que deseja apagar todos os dados?"):
                    if db.apagar_historico():
                        ocupadas, entradas, saidas, faturamento = 0, 0, 0, 0.0
                        print("\nDados zerados com sucesso!")
                else:
                    print("\nOperação cancelada.")
            case 0:
                print("\nEncerrando o SmartPark... Até logo!")
                rel.mostrar_resumo_final(entradas, saidas, faturamento)
                executando = False
            case _:
                if opcao != -1:
                    print("\nOpção inexistente! Escolha uma opção de 0 a 8.")


if __name__ == "__main__":
    main()
