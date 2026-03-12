from loja import Loja, Cliente, Funcionario, Gerente, Passeio, Venda
from datetime import date, time

loja = Loja()

def cadastrar_cliente():
    cpf = int(input("Qual o cpf "))
    nome = input("Qual o nome ")
    email = input("Qual o email ")
    telefone = int(input("Qual o telefone "))
    cliente = Cliente(cpf, nome, email, telefone)
    loja.adicionar_cliente(cliente)

def cadastrar_funcionario():
    cpf = int(input("Qual o cpf "))
    nome = input("Qual o nome ")
    email = input("Qual o email ")
    telefone = int(input("Qual o telefone "))
    salario = float(input("Qual o salario "))
    comissao = float(input("Qual a comissao "))
    funcionario = Funcionario(cpf, nome, email, telefone, salario, comissao)
    loja.adicionar_funcionario(funcionario)

def cadastrar_gerente():
    cpf = int(input("Qual o cpf "))
    nome = input("Qual o nome ")
    email = input("Qual o email ")
    telefone = int(input("Qual o telefone "))
    salario = float(input("Qual o salario "))
    gerente = Gerente(cpf, nome, email, telefone, salario, 0.0)
    loja.adicionar_gerente(gerente)

def adicionar_passeio():
    origem = input("Qual a origem")
    destino = input("Qual o destino")
    tipo = input("Qual o tipo ")
    dia = int(input("Qual o dia "))
    mes = int(input("Qual o mes "))
    ano = int(input("Qual o ano "))
    data = date(ano, mes, dia)
    data = data.strftime("%Y-%m-%d")
    hora = int(input("Qual a hora de saida "))
    minuto = int(input("Qual o minuto de saida "))
    hora_saida = time(hora, minuto, 0)
    hora_saida = hora_saida.strftime("%H:%M:%S")
    hora1 = int(input("Qual a hora de chegada"))
    minuto1 = int(input("Qual o minuto de chegada"))
    hora_chegada = time(hora1, minuto1, 0)
    hora_chegada = hora_chegada.strftime("%H:%M:%S")
    valor = float(input("Qual o valor "))
    vagas_totais = int(input("Quais as vagas totais "))
    passeio = Passeio(origem, destino, tipo, data, hora_saida, hora_chegada, valor, vagas_totais)
    loja.adicionar_passeio(passeio)

def adicionar_passeio_estoque():
    passeios = loja.get_passeio()
    for passeio in passeios.values():
        print(passeio.exibir_dados())
    id1 = int(input("Qual o id do passeio que voce quer adicionar ao estoque "))
    loja.adicionar_passeio_estoque(passeios[id1])


def adicionar_venda():
    cliente = int(input("Qual o cpf do cliente "))
    funcionario = int(input("Qual o id do funcionario "))
    passeio = int(input("Qual o id do passeio "))
    clientes = loja.get_cliente()
    funcionarios = loja.get_funcionario()
    passeios = loja.get_passeio()
    cliente1 = clientes.get(cliente)
    funcionario1 = funcionarios.get(funcionario)
    passeio1 = passeios.get(passeio)
    if cliente1 is not None and funcionario1 is not None and passeio1 is not None:
        venda = Venda(cliente1, funcionario1, passeio1)
        loja.adicionar_venda(venda)

def exibir_dados_cliente():
    clientes = loja.get_cliente()
    for cliente in clientes.values():
        print("-" * 18)
        print(cliente.exibir_dados())
    input("aperte enter para continuar ")

def exibir_dados_funcionario():
    funcionarios = loja.get_funcionario()
    for funcionario in funcionarios.values():
        print("-" * 18)
        print(funcionario.exibir_dados())
    input("aperte enter para continuar ")

def exibir_dados_gerente():
    gerentes = loja.get_gerente()
    for gerente in gerentes.values():
        print("-" * 18)
        print(gerente.exibir_dados())
    input("aperte enter para continuar ")

def exibir_dados_passeio():
    passeios = loja.get_passeio()
    for passeio in passeios.values():
        print("-" * 18)
        print(passeio.exibir_dados())
    input("aperte enter para continuar ")

def exibir_dados_estoque():
    estoque = loja.get_estoque()
    passeios = estoque.get_passeio()
    for passeio in passeios.values():
        print("-" * 18)
        print(passeio.exibir_dados())
    input("aperte enter para continuar")

def exibir_venda():
    vendas = loja.get_venda()
    for venda in vendas.values():
        print("-" * 18)
        print(venda.exibir_dados())
    input("aperte enter para continuar ")

def exibir_receita():
    print("-" * 18)
    print(loja.get_receita())
    input("aperte enter para continuar ")

def remover_cliente():
    cpf = int(input("Qual o cpf do cliente que voce quer remover "))
    cliente = loja.get_cliente()
    if cpf in cliente.keys():
        loja.remover_cliente(cpf)

def remover_funcionario():
    id1 = int(input("Qual o id do funcionario que voce quer remover "))
    funcionario = loja.get_funcionario()
    if id1 in funcionario.keys():
        loja.remover_funcionario(id1)

def remover_gerente():
    id1 = int(input("Qual o id do gerente que voce quer remover "))
    gerente = loja.get_gerente()
    if id1 in gerente.keys():
        loja.remover_gerente(id1)

def remover_passeio():
    id1 = int(input("Qual o id do passeio que voce quer remover "))
    passeio = loja.get_passeio()
    if id1 in passeio.keys():
        loja.remover_passeio(id1)

def remover_estoque_passeio():
    id1 = int(input("Qual o id do passeio que voce quer remover"))
    passeio = loja.get_passeio()
    if id1 in passeio.keys():
        loja.remover_estoque_passeio(id1)

menu = (f'1 cadastrar cliente'
        f'\n 2 cadastrar funcionario'
        f'\n 3 cadastrar gerente'
        f'\n 4 adicionar passeio'
        f'\n 5 adicionar passeio ao estoque'
        f'\n 6 adicionar venda'
        f'\n 7 exibir dados do cliente'
        f'\n 8 exibir dados do funcionario'
        f'\n 9 exibir dados do gerente'
        f'\n 10 exibir dados do passeio'
        f'\n 11 exibir dados do estoque'
        f'\n 12 exibir dados da venda '
        f'\n 13 exibir receita'
        f'\n 14 remover cliente'
        f'\n 15 remover funcionario'
        f'\n 16 remover gerente'
        f'\n 17 remover passeio'
        f'\n 18 remover passeio do estoque'
        f'\n 19 sair ')

opcao = int(input(menu))

while opcao != 19:
    if opcao == 1:
        cadastrar_cliente()
    elif opcao == 2:
        cadastrar_funcionario()
    elif opcao == 3:
        cadastrar_gerente()
    elif opcao == 4:
        adicionar_passeio()
    elif opcao == 5:
        adicionar_passeio_estoque()
    elif opcao == 6:
        adicionar_venda()
    elif opcao == 7:
        exibir_dados_cliente()
    elif opcao == 8:
        exibir_dados_funcionario()
    elif opcao == 9:
        exibir_dados_gerente()
    elif opcao == 10:
        exibir_dados_passeio()
    elif opcao == 11:
        exibir_dados_estoque()
    elif opcao == 12:
        exibir_venda()
    elif opcao == 13:
        exibir_receita()
    elif opcao == 14:
        remover_cliente()
    elif opcao == 15:
        remover_funcionario()
    elif opcao == 16:
        remover_gerente()
    elif opcao == 17:
        remover_passeio()
    elif opcao == 18:
        remover_estoque_passeio()
    opcao = int(input(menu))