
import mysql.connector


def conectar():
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="",
        database="smartpark",
    )


def executar(sql, valores=()):
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(sql, valores)
        conexao.commit()
        conexao.close()
    except Exception as erro:
        print("\nErro ao gravar no MySQL:", erro)


def carregar_estado():
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("SELECT vagas_ocupadas, total_entradas, total_saidas, faturamento FROM estado WHERE id_estado = 1")
        linha = cursor.fetchone()
        conexao.close()
        return linha[0], linha[1], linha[2], float(linha[3])
    except Exception as erro:
        print("\nNão foi possível conectar ao MySQL:", erro)


def salvar_estado(ocupadas, entradas, saidas, faturamento):
    executar("UPDATE estado SET vagas_ocupadas = %s, total_entradas = %s, total_saidas = %s, faturamento = %s WHERE id_estado = 1",
             (ocupadas, entradas, saidas, faturamento))


def registrar_movimentacao(tipo, horas=None, valor=0.0):
    executar("INSERT INTO movimentacoes (tipo, horas, valor, data) VALUES (%s, %s, %s, CURDATE())", (tipo, horas, valor))


def deletar_historico():
    executar("DELETE FROM movimentacoes")
    executar("UPDATE estado SET vagas_ocupadas = 0, total_entradas = 0, total_saidas = 0, faturamento = 0 WHERE id_estado = 1")
