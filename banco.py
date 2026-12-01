# ============================================
# banco.py - Integração do SmartPark com o MySQL
#
# Instalar o conector (uma vez só, no terminal):
#     pip install mysql-connector-python
#
# CRUD usado neste arquivo:
#   SELECT -> carregar_estado(), listar_movimentacoes()
#   INSERT -> registrar_movimentacao()
#   UPDATE -> salvar_estado()
#   DELETE -> apagar_historico()
# ============================================

import mysql.connector
from mysql.connector import Error

import config as cfg


def conectar():
    """Abre e devolve uma conexão com o banco smartpark."""
    return mysql.connector.connect(
        host=cfg.DB_HOST,
        port=cfg.DB_PORTA,
        user=cfg.DB_USUARIO,
        password=cfg.DB_SENHA,
        database=cfg.DB_NOME,
    )


# ---------- SELECT ----------
def carregar_estado():
    """
    Lê os contadores salvos no banco.
    Retorna: (vagas_ocupadas, total_entradas, total_saidas, faturamento)
    Se não conseguir conectar, retorna None (o main.py avisa e encerra,
    para não sobrescrever os dados salvos com zeros).
    """
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT vagas_ocupadas, total_entradas, total_saidas, faturamento "
            "FROM estado WHERE id = 1"
        )
        linha = cursor.fetchone()
        cursor.close()
    except Error as erro:
        print(f"Erro ao carregar dados do banco: {erro}")
        return None
    else:
        if linha is None:
            return 0, 0, 0, 0.0
        return int(linha[0]), int(linha[1]), int(linha[2]), float(linha[3])
    finally:
        if conexao is not None and conexao.is_connected():
            conexao.close()


# ---------- UPDATE ----------
def salvar_estado(vagas_ocupadas, total_entradas, total_saidas, faturamento):
    """Grava os contadores atuais no banco. Retorna True se deu certo."""
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(
            "UPDATE estado SET vagas_ocupadas = %s, total_entradas = %s, "
            "total_saidas = %s, faturamento = %s WHERE id = 1",
            (vagas_ocupadas, total_entradas, total_saidas, faturamento),
        )
        conexao.commit()
        cursor.close()
        return True
    except Error as erro:
        print(f"Erro ao salvar dados no banco: {erro}")
        return False
    finally:
        if conexao is not None and conexao.is_connected():
            conexao.close()


# ---------- INSERT ----------
def registrar_movimentacao(tipo, horas=None, valor=0.0):
    """
    Grava uma entrada ou saída no histórico.
    tipo: "ENTRADA" ou "SAIDA"
    Retorna True se deu certo.
    """
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO movimentacoes (tipo, horas, valor) VALUES (%s, %s, %s)",
            (tipo, horas, valor),
        )
        conexao.commit()
        cursor.close()
        return True
    except Error as erro:
        print(f"Erro ao registrar movimentação: {erro}")
        return False
    finally:
        if conexao is not None and conexao.is_connected():
            conexao.close()


# ---------- SELECT ----------
def listar_movimentacoes(limite=10):
    """
    Mostra na tela as últimas movimentações gravadas no banco.
    """
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT id, tipo, horas, valor, data_hora FROM movimentacoes "
            "ORDER BY id DESC LIMIT %s",
            (limite,),
        )
        linhas = cursor.fetchall()
        cursor.close()
    except Error as erro:
        print(f"Erro ao listar movimentações: {erro}")
    else:
        print(f"\n--- Últimas {limite} movimentações ---")
        if len(linhas) == 0:
            print("Nenhuma movimentação registrada.")
        for linha in linhas:
            horas = "-" if linha[2] is None else str(linha[2]) + "h"
            print(f"#{linha[0]:<4} {linha[1]:<8} {horas:<5} "
                  f"R$ {float(linha[3]):>7.2f}   {linha[4]:%d/%m/%Y %H:%M}")
    finally:
        if conexao is not None and conexao.is_connected():
            conexao.close()


# ---------- DELETE ----------
def apagar_historico():
    """
    Apaga todas as movimentações e zera os contadores.
    Útil para recomeçar os testes do zero. Retorna True se deu certo.
    """
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM movimentacoes")
        cursor.execute(
            "UPDATE estado SET vagas_ocupadas = 0, total_entradas = 0, "
            "total_saidas = 0, faturamento = 0 WHERE id = 1"
        )
        conexao.commit()
        cursor.close()
        return True
    except Error as erro:
        print(f"Erro ao apagar histórico: {erro}")
        return False
    finally:
        if conexao is not None and conexao.is_connected():
            conexao.close()
