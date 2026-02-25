from funcionario import Funcionario

#gerente herda de funcionario
class Gerente(Funcionario):
    def __init__(self, cpf, nome, email, telefone, salario, comissao):
        super().__init__(cpf, nome, email, telefone, salario, comissao)