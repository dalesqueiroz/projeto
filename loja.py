from cliente import Cliente
from passeio import Passeio
from funcionario import Funcionario
from venda import Venda
from estoque import Estoque
from gerente import Gerente
from cliente_banco import ClienteBanco
from funcionario_banco import FuncionarioBanco
from venda_banco import VendaBanco
from gerente_banco import GerenteBanco
from passeio_banco import PasseioBanco
from estoque_banco import EstoqueBanco
from loja_banco import LojaBanco

class Loja:
    def __init__(self):
        self.__id1 = 1
        self.__cliente = {}
        self.__funcionario = {}
        self.__gerente = {}
        self.__passeio = {}
        self.__venda = {}
        self.__estoque = Estoque()
        self.__receita = 0.0
        self.__cliente_banco = ClienteBanco()
        self.__funcionario_banco = FuncionarioBanco()
        self.__venda_banco = VendaBanco()
        self.__gerente_banco = GerenteBanco()
        self.__passeio_banco = PasseioBanco()
        self.__estoque_banco = EstoqueBanco()
        self.__loja_banco = LojaBanco()
        self.adicionar_estoque()
        self.adicionar_loja()


    #os getters da loja
    def get_cliente(self):
        self.__cliente = {}
        clientes = self.__cliente_banco.listar_clientes()
        for cliente in clientes:
            cliente1 = Cliente(cliente["cpf"], cliente["nome"], cliente["email"], cliente["telefone"])
            dicionario = {cliente1.get_cpf(): cliente1}
            self.__cliente.update(dicionario)
        return self.__cliente

    def get_funcionario(self):
        self.__funcionario = {}
        funcionarios = self.__funcionario_banco.listar_funcionarios()
        for funcionario in funcionarios:
            funcionario1 = Funcionario(funcionario["cpf"], funcionario["nome"],
                                       funcionario["email"], funcionario["telefone"],
                                       funcionario["salario"], funcionario["comissao"])
            funcionario1.set_comissao1(funcionario["comissao1"])
            funcionario1.set_id(funcionario["id1"])
            dicionario = {funcionario1.get_id(): funcionario1}
            self.__funcionario.update(dicionario)
        return self.__funcionario

    def get_passeio(self):
        self.__passeio = {}
        passeios = self.__passeio_banco.listar_passeio()
        for passeio in passeios:
            passeio1 = Passeio(passeio["origem"],passeio["destino"],
                               passeio["tipo"], passeio["data"], passeio["hora_saida"],
                               passeio["hora_chegada"], passeio["valor"],
                               passeio["vagas_totais"])
            passeio1.set_id(passeio["id1"])
            passeio1.set_vagas_preenchidas(passeio["vagas_preenchidas"])
            dicionario = {passeio1.get_id(): passeio1}
            self.__passeio.update(dicionario)
        return self.__passeio

    def get_venda(self):
        self.__venda = {}
        vendas = self.__venda_banco.listar_venda()
        funcionarios = self.get_funcionario()
        clientes = self.get_cliente()
        passeios = self.get_passeio()
        for venda in vendas:
            cliente = clientes[venda["cliente"]]
            funcionario = funcionarios[venda["funcionario"]]
            passeio = passeios[venda["passeio"]]
            venda1 = Venda(cliente, funcionario, passeio)
            venda1.set_codigo(venda["codigo"])
            dicionario = {venda1.get_codigo(): venda1}
            self.__venda.update(dicionario)
        return self.__venda

    def get_gerente(self):
        self.__gerente = {}
        gerentes = self.__gerente_banco.listar_gerente()
        for gerente in gerentes:
            gerente1 = Gerente(gerente["cpf"], gerente["nome"], gerente["email"],
                               gerente["telefone"], gerente["salario"],
                               gerente["comissao"])
            gerente1.set_id(gerente["id1"])
            dicionario = {gerente1.get_id(): gerente1}
            self.__gerente.update(dicionario)
        return self.__gerente

    def get_estoque(self):
        self.__estoque = Estoque()
        passeios = self.__estoque_banco.listar_passeio()
        for passeio in passeios:
            passeio1 = Passeio(passeio["origem"], passeio["destino"],
                               passeio["tipo"], passeio["data"], passeio["hora_saida"],
                               passeio["hora_chegada"], passeio["valor"],
                               passeio["vagas_totais"])
            passeio1.set_id(passeio["id1"])
            self.__estoque.adicionar_passeio(passeio1)
        return self.__estoque

    def get_receita(self):
        self.__receita = 0.0
        loja = self.__loja_banco.listar_loja()
        for item in loja:
            self.__receita = item["receita"]
        return self.__receita

    #adiciona o cliente ao dicionario e coloca o cpf como chave
    def adicionar_cliente(self, cliente : Cliente):
        self.__cliente_banco.adicionar_cliente(cliente)

    #remove o cliente do dicionario se o cliente não estiver no dicionario retorna None
    def remover_cliente(self, cpf):
        self.__cliente_banco.remove_cliente(cpf)

    #adiciona o funcionario ao dicionario e coloca o id como chave
    def adicionar_funcionario(self, funcionario : Funcionario):
        self.__funcionario_banco.adicionar_funcionario(funcionario)

    #remove o funcionario do dicionario se o funcionario não estiver no dicionario retorna None
    def remover_funcionario(self, id1):
        self.__funcionario_banco.remove_funcionario(id1)

    #adiciona a venda ao dicionario de venda e adiciona a comissao do funcionario
    def adicionar_venda(self, venda : Venda):
        estoque = self.get_estoque()
        passeio = venda.get_passeio()
        passeio1 = estoque.get_passeio()
        if passeio.get_id() in passeio1.keys() and passeio.get_vagas_totais() > passeio.get_vagas_preenchidas():
            self.__venda_banco.adicionar_venda(venda)
            id1 = passeio.get_id()
            self.__passeio_banco.adicionar_vagas(id1)
            comissao = venda.calcular_comissao()
            funcionario_id = venda.get_funcionario().get_id()
            valor = venda.get_valor()
            self.__funcionario_banco.adicionar_comissao(comissao, funcionario_id)
            self.__loja_banco.adicionar_receita(valor)

    #adiciona o gerente ao dicionario e coloca o id como chave
    def adicionar_gerente(self, gerente : Gerente):
        self.__gerente_banco.adicionar_gerente(gerente)

    #remove o gerente do dicionario se o gerente não estiver no dicionario retorna None
    def remover_gerente(self, id1):
        self.__gerente_banco.remove_gerente(id1)

    def adicionar_passeio(self, passeio):
        self.__passeio_banco.adicionar_passeio(passeio)

    def remover_passeio(self, id1):
        self.__passeio_banco.remover_passeio(id1)

    def remover_estoque_passeio(self, id1):
        self.__estoque_banco.remover_estoque_passeio(id1)


    def adicionar_passeio_estoque(self, passeio):
        estoque = self.get_estoque()
        passeio1 = estoque.get_passeio()
        passeio2 = self.get_passeio()
        if not passeio.get_id() in passeio1.keys() and passeio.get_id() in passeio2.keys():
            self.__estoque_banco.adicionar_passeio(passeio.get_id())


    def adicionar_estoque(self):
        estoque = self.__estoque_banco.listar_estoque()
        if not estoque:
            self.__estoque_banco.adicionar_estoque()

    def adicionar_loja(self):
        loja = self.__loja_banco.listar_loja()
        if not loja:
            self.__loja_banco.adicionar_loja()