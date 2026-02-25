import mysql.connector

class Conexao:
    def __init__(self):
        self.__conexao = mysql.connector.connect(host="127.0.0.1", user="root", password="root", database="Loja_de_Passeio")
        self.__mysql = self.__conexao.cursor(dictionary=True)

    def executar(self, sql, parametros = None):
        self.__mysql.execute(sql, parametros or ())
        self.__conexao.commit()

    def listar(self, sql, parametros = None):
        self.__mysql.execute(sql, parametros or ())
        dados  = self.__mysql.fetchall()
        return dados