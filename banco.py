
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
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(sql, valores)
    conexao.commit()
    conexao.close()


def carregar_estado():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT vagas_ocupadas, total_entradas, total_saidas, faturamento FROM estado WHERE id = 1")
    linha = cursor.fetchone()
    conexao.close()
    return linha[0], linha[1], linha[2], float(linha[3])


def salvar_estado(ocupadas, entradas, saidas, faturamento):
    executar("UPDATE estado SET vagas_ocupadas = %s, total_entradas = %s, total_saidas = %s, faturamento = %s WHERE id = 1",
             (ocupadas, entradas, saidas, faturamento))


def registrar_entrada():
    executar("INSERT INTO veiculos_estacionados (data_entrada) VALUES (CURDATE())")


def registrar_saida():
    executar("DELETE FROM veiculos_estacionados ORDER BY id LIMIT 1")
