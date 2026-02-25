from conexao import Conexao
from funcionario import Funcionario


class FuncionarioBanco:
    def __init__(self):
        self.__mysql = Conexao()

    def adicionar_funcionario(self, funcionario : Funcionario):
        sql = "INSERT INTO Funcionario(cpf, nome, email, telefone, salario, comissao, comissao1) values (%s, %s, %s, %s, %s, %s, %s)"
        parametros = (funcionario.get_cpf(), funcionario.get_nome(), funcionario.get_email(), funcionario.get_telefone(),
                      funcionario.get_salario(), funcionario.get_comissao(), funcionario.get_comissao1())
        self.__mysql.executar(sql, parametros)

    def adicionar_comissao(self, comissao, id1):
        sql = "UPDATE Funcionario SET comissao1 = %s WHERE id1 = %s"
        parametros = (comissao, id1)
        self.__mysql.executar(sql, parametros)

    def listar_funcionarios(self):
        sql = "SELECT * FROM Funcionario"
        funcionarios = self.__mysql.listar(sql)
        return funcionarios

    def remove_funcionario(self, id1):
        sql = "DELETE FROM Funcionario WHERE id1 = %s"
        parametros = (id1,)
        self.__mysql.executar(sql, parametros)