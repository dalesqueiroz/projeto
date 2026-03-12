import sqlite3

class Conexao:
    def __init__(self):
        self.__conexao = sqlite3.connect("Loja_de_Passeio.db")
        self.__conexao.execute("PRAGMA foreign_keys = ON")
        self.__conexao.row_factory = sqlite3.Row
        self.__sql = self.__conexao.cursor()

    def executar(self, sql, parametro = None):
        self.__sql.execute(sql, parametro or ())
        self.__conexao.commit()

    def listar(self, sql, parametro = None):
        self.__sql.execute(sql, parametro or ())
        dados = self.__sql.fetchall()
        for i in range(len(dados)):
            dados[i] = dict(dados[i])
        return dados