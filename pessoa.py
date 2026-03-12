class Pessoa:

    def __init__(self, cpf, nome, email, telefone):
        self.__cpf = cpf
        self.__nome = nome
        self.__email = email
        self.__telefone = telefone

    #getters de pessoa
    def get_cpf(self):
        return self.__cpf

    def get_nome(self):
        return self.__nome

    def get_email(self):
        return self.__email

    #setters de pessoa
    def get_telefone(self):
        return self.__telefone

    def set_email(self, email):
        self.__email = email

    def set_telefone(self, telefone):
        self.__telefone = telefone

    #retorna dados de pessoa
    def exibir_dados(self):
        mensagem = (f'cpf {self.__cpf}'
        f'\n nome {self.__nome}'
        f'\n email {self.__email}'
        f'\n telefone {self.__telefone}')
        return mensagem