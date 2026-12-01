
import mysql.connector
from mysql.connector import Error
import config as cfg


def conectar():
    return mysql.connector.connect(
        host=cfg.DB_HOST,
        port=cfg.DB_PORTA,
        user=cfg.DB_USUARIO,
        password=cfg.DB_SENHA,
        database=cfg.DB_NOME,
    )


def fechar(conexao):
    if conexao is not None and conexao.is_connected():
        conexao.close()


# SELECT
def carregar_estado():
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("SELECT vagas_ocupadas, total_entradas, total_saidas, faturamento FROM estado WHERE id = 1")
        linha = cursor.fetchone()
    except Error as erro:
        print("Erro ao carregar dados do banco:", erro)
        return None
    else:
        if linha is None:
            return 0, 0, 0, 0.0
        return int(linha[0]), int(linha[1]), int(linha[2]), float(linha[3])
    finally:
        fechar(conexao)


# UPDATE
def salvar_estado(ocupadas, entradas, saidas, faturamento):
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql = "UPDATE estado SET vagas_ocupadas = %s, total_entradas = %s, total_saidas = %s, faturamento = %s WHERE id = 1"
        cursor.execute(sql, (ocupadas, entradas, saidas, faturamento))
        conexao.commit()
        return True
    except Error as erro:
        print("Erro ao salvar dados no banco:", erro)
        return False
    finally:
        fechar(conexao)


# INSERT
def registrar_movimentacao(tipo, horas=None, valor=0.0):
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql = "INSERT INTO movimentacoes (tipo, horas, valor) VALUES (%s, %s, %s)"
        cursor.execute(sql, (tipo, horas, valor))
        conexao.commit()
        return True
    except Error as erro:
        print("Erro ao registrar movimentação:", erro)
        return False
    finally:
        fechar(conexao)


# SELECT
def listar_movimentacoes(limite=10):
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql = "SELECT id, tipo, horas, valor, data_hora FROM movimentacoes ORDER BY id DESC LIMIT %s"
        cursor.execute(sql, (limite,))
        linhas = cursor.fetchall()
    except Error as erro:
        print("Erro ao listar movimentações:", erro)
    else:
        print("\n======= HISTÓRICO (BANCO) =======")
        if len(linhas) == 0:
            print("Nenhuma movimentação registrada.")
        for linha in linhas:
            horas = "-" if linha[2] is None else str(linha[2]) + "h"
            data = linha[4].strftime("%d/%m/%Y %H:%M")
            print(f"#{linha[0]} {linha[1]:<8} {horas:<4} R$ {float(linha[3]):.2f}  {data}")
        print("=================================")
    finally:
        fechar(conexao)


# DELETE
def apagar_historico():
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM movimentacoes")
        cursor.execute("UPDATE estado SET vagas_ocupadas = 0, total_entradas = 0, total_saidas = 0, faturamento = 0 WHERE id = 1")
        conexao.commit()
        return True
    except Error as erro:
        print("Erro ao apagar dados:", erro)
        return False
    finally:
        fechar(conexao)
