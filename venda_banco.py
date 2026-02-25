from conexao import Conexao
from venda import Venda

class VendaBanco:
    def __init__(self):
        self.__mysql = Conexao()

    def adicionar_venda(self, venda : Venda):
        sql = "INSERT INTO Venda(cliente, funcionario, passeio, valor) VALUES (%s, %s, %s, %s)"
        parametros = (venda.get_cliente().get_cpf(), venda.get_funcionario().get_id(),
                      venda.get_passeio().get_id(), venda.get_valor())
        self.__mysql.executar(sql, parametros)

    def listar_venda(self):
        sql = "SELECT * from Venda"
        vendas = self.__mysql.listar(sql)
        return vendas
