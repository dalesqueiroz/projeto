from cliente import Cliente
from conexao import Conexao

class ClienteBanco:
    def __init__(self):
        self.__mysql = Conexao()

    def adicionar_cliente(self, cliente : Cliente):
        sql = "INSERT INTO Cliente(cpf, nome, email, telefone) VALUES (%s, %s, %s, %s)"
        parametros = (cliente.get_cpf(), cliente.get_nome(), cliente.get_email(), cliente.get_telefone())
        self.__mysql.executar(sql, parametros)

    def listar_clientes(self):
        sql = "SELECT * FROM Cliente"
        cliente  = self.__mysql.listar(sql)
        return cliente

    def remove_cliente(self, cpf):
        sql = "DELETE FROM Cliente WHERE cpf = %s"
        parametros = (cpf,)
        self.__mysql.executar(sql, parametros)

