from cliente import Cliente
from funcionario import Funcionario
from gerente import Gerente
from venda import Venda
from conexao import Conexao

class LojaBanco:
    def __init__(self):
        self.__mysql = Conexao()


    def adicionar_loja(self):
        sql = "INSERT INTO LOJA(id1, estoque, receita) VALUES(?, ?, ?)"
        parametros = (1, 1, 0.0)
        self.__mysql.executar(sql, parametros)



    def adicionar_receita(self, receita):
        sql = "UPDATE Loja SET receita = receita + ?"
        parametros = (receita,)
        self.__mysql.executar(sql, parametros)

    def listar_loja(self):
        sql = "SELECT * FROM Loja"
        loja = self.__mysql.listar(sql)
        return loja