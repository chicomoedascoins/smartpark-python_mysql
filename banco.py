
import mysql.connector


def conectar():
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="",
        database="smartpark",
    )


# INSERT, UPDATE e DELETE
def executar(sql, valores=()):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(sql, valores)
    conexao.commit()
    conexao.close()


# SELECT
def consultar(sql, valores=()):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(sql, valores)
    linhas = cursor.fetchall()
    conexao.close()
    return linhas


def carregar_estado():
    linha = consultar("SELECT vagas_ocupadas, total_entradas, total_saidas, faturamento FROM estado WHERE id = 1")[0]
    return int(linha[0]), int(linha[1]), int(linha[2]), float(linha[3])


def salvar_estado(ocupadas, entradas, saidas, faturamento):
    executar("UPDATE estado SET vagas_ocupadas = %s, total_entradas = %s, total_saidas = %s, faturamento = %s WHERE id = 1",
             (ocupadas, entradas, saidas, faturamento))


def registrar_movimentacao(tipo, horas=None, valor=0.0):
    executar("INSERT INTO movimentacoes (tipo, horas, valor) VALUES (%s, %s, %s)", (tipo, horas, valor))


def listar_movimentacoes():
    linhas = consultar("SELECT id, tipo, horas, valor, data_hora FROM movimentacoes ORDER BY id DESC LIMIT 10")
    print("\n======= HISTÓRICO (BANCO) =======")
    if len(linhas) == 0:
        print("Nenhuma movimentação registrada.")
    for linha in linhas:
        horas = "-" if linha[2] is None else str(linha[2]) + "h"
        print(f"#{linha[0]} {linha[1]:<8} {horas:<4} R$ {float(linha[3]):.2f}  {linha[4]:%d/%m/%Y %H:%M}")
    print("=================================")


def apagar_historico():
    executar("DELETE FROM movimentacoes")
    executar("UPDATE estado SET vagas_ocupadas = 0, total_entradas = 0, total_saidas = 0, faturamento = 0 WHERE id = 1")
