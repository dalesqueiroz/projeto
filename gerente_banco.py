from conexao import Conexao
from gerente import Gerente


class GerenteBanco:
    def __init__(self):
        self.__mysql = Conexao()

    def adicionar_gerente(self, gerente : Gerente):
        sql = "INSERT INTO Gerente(cpf, nome, email, telefone, salario, comissao, comissao1) values (%s, %s, %s, %s, %s, %s, %s)"
        parametros = (gerente.get_cpf(), gerente.get_nome(), gerente.get_email(), gerente.get_telefone(),
                      gerente.get_salario(), gerente.get_comissao(), gerente.get_comissao1())
        self.__mysql.executar(sql, parametros)

    def listar_gerente(self):
        sql = "SELECT * FROM Gerente"
        gerente = self.__mysql.listar(sql)
        return gerente

    def remove_gerente(self, id1):
        sql = "DELETE FROM Gerente WHERE id1 = %s"
        parametros = (id1,)
        self.__mysql.executar(sql, parametros)