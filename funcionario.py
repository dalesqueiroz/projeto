from pessoa import Pessoa

#funcionario herda de pessoa
class Funcionario(Pessoa):
    def __init__(self, cpf, nome, email, telefone, salario, comissao):
        super().__init__(cpf, nome, email, telefone)
        self.__id1 = 0
        self.__salario = salario
        #porcentagem
        self.__comissao = comissao
        #comissao recebida
        self.__comissao1 = 0.0

    #getters de funcionario
    def get_id(self):
        return self.__id1

    def get_salario(self):
        return self.__salario

    def get_comissao(self):
        return self.__comissao

    def get_comissao1(self):
        return self.__comissao1

    #setters de funcionario
    def set_id(self, id1):
        self.__id1 = id1

    def set_salario(self, salario):
        self.__salario = salario

    def set_comissao(self, comissao):
        self.__comissao = comissao

    def set_comissao1(self, comissao1):
        self.__comissao1 = comissao1

    #adiciona o valor a comissao
    def adicionar_comissao(self, comissao):
        self.__comissao += comissao

    #retorna dados de funcionario
    def exibir_dados(self):
        dados = (f'{super().exibir_dados()}'
              f'\nid {self.__id1}'
              f'\n salario {self.__salario}'
              f'\n comissao {self.__comissao}'
              f'\n comissao1 {self.__comissao1}')
        return dados