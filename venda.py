from cliente import Cliente
from funcionario import Funcionario
from passeio import Passeio

class Venda:
    def __init__(self, cliente : Cliente, funcionario : Funcionario, passeio : Passeio):
        self.__codigo = 0
        self.__cliente = cliente
        self.__funcionario = funcionario
        self.__passeio = passeio
        self.__valor = passeio.get_valor()


    #getters de venda
    def get_codigo(self):
        return self.__codigo

    def get_cliente(self):
        return self.__cliente

    def get_funcionario(self):
        return self.__funcionario

    def get_passeio(self):
        return self.__passeio

    def get_valor(self):
        return self.__valor

    def set_codigo(self, codigo):
        self.__codigo = codigo

    #calcula a comissão
    def calcular_comissao(self):
        comissao = self.__valor * self.__funcionario.get_comissao() / 100
        return comissao

    #retorna os dados de venda
    def exibir_dados(self):
        dados = (f'codigo {self.__codigo}'
              f' \ncliente {self.__cliente.exibir_dados()}'
              f' \nfuncionario {self.__funcionario.exibir_dados()}'
              f' \npasseio {self.__passeio.exibir_dados()}'
              f' \nvalor {self.__valor}')
        return dados