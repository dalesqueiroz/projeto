from cliente import Cliente
from funcionario import Funcionario
from gerente import Gerente
from venda import Venda
from conexao import Conexao

class LojaBanco:
    def __init__(self):
        self.__mysql = Conexao()

    def adicionar_cliente(self, cliente : Cliente):
        sql = "INSERT INTO Loja_Cliente(cliente, loja) Values(%s, %s)"
        parametros = (cliente.get_cpf(), 1)
        self.__mysql.executar(sql, parametros)

    def adicionar_funcionario(self, funcionario : Funcionario):
        sql = "INSERT INTO Loja_Funcionario(funcionario, loja) Values(%s, %s)"
        parametros = (funcionario.get_id(), 1)
        self.__mysql.executar(sql, parametros)

    def adicionar_gerente(self, gerente : Gerente):
        sql = "INSERT INTO Loja_Gerente(gerente, loja) Values(%s, %s)"
        parametros = (gerente.get_id(), 1)
        self.__mysql.executar(sql, parametros)

    def adicionar_venda(self, venda : Venda):
        sql = "INSERT INTO Loja_Venda(venda, loja) Values(%s,%s)"
        parametros = (venda.get_codigo(), 1)
        self.__mysql.executar(sql, parametros)

    def adicionar_loja(self):
        sql = "INSERT INTO Loja( id1, estoque, receita) values(%s, %s, %s)"
        parametros = (1, 1, 0.0)
        self.__mysql.executar(sql, parametros)

    def adicionar_receita(self, receita):
        sql = "UPDATE Loja SET receita = receita + %s"
        parametros = (receita,)
        self.__mysql.executar(sql, parametros)

    def listar_cliente(self):
        sql = "SELECT * FROM Cliente INNER JOIN Loja_Cliente on Cliente.id1 = Loja_Cliente.cliente"
        cliente = self.__mysql.listar(sql)
        return cliente

    def listar_funcionario(self):
        sql = "SELECT * FROM Funcionario INNER JOIN Loja_Funcionario on Funcionario.id1 = Loja_Funcionario.funcionario"
        funcionario = self.__mysql.listar(sql)
        return funcionario

    def listar_gerente(self):
        sql = "SELECT * FROM Gerente INNER JOIN Loja_Gerente on Gerente.id1 = Loja_Gerente.gerente"
        cliente = self.__mysql.listar(sql)
        return cliente

    def listar_venda(self):
        sql = "SELECT * FROM Venda INNER JOIN Loja_Venda on Venda.codigo = Loja_Venda.venda"
        venda = self.__mysql.listar(sql)
        return venda

    def listar_loja(self):
        sql = "SELECT * FROM Loja"
        loja = self.__mysql.listar(sql)
        return loja