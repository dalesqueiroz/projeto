from datetime import datetime

class Passeio:
    def __init__(self, origem, destino, tipo, data, hora_saida, hora_chegada, valor, vagas_totais):
        self.__id1 = 0
        self.__origem = origem
        self.__destino = destino
        self.__tipo = tipo
        self.__data = data
        self.__hora_saida = hora_saida
        self.__hora_chegada = hora_chegada
        self.__valor = valor
        self.__vagas_totais = vagas_totais
        self.__vagas_preenchidas = 0

    #getters de passeio
    def get_id(self):
        return self.__id1

    def get_origem(self):
        return self.__origem

    def get_destino(self):
        return self.__destino

    def get_tipo(self):
        return self.__tipo

    def get_data(self):
        return self.__data

    def get_hora_saida(self):
        return self.__hora_saida

    def get_hora_chegada(self):
        return self.__hora_chegada

    def get_valor(self):
        return self.__valor

    def get_vagas_totais(self):
        return self.__vagas_totais

    def get_vagas_preenchidas(self):
        return self.__vagas_preenchidas

    #setters de passeio
    def set_id(self, id1):
        self.__id1 = id1
    def set_origem(self, origem):
        self.__origem = origem

    def set_destino(self, destino):
        self.__destino = destino

    def set_tipo(self, tipo):
        self.__tipo = tipo

    def set_data(self, data):
        if isinstance(data, str):
            data = datetime.strptime(data, "%d/%m/%Y")
        self.__data = data

    def set_hora_saida(self, hora_saida):
        hora_saida = int(hora_saida)
        self.__hora_saida = hora_saida

    def set_hora_chegada(self, hora_chegada):
        hora_chegada =  int(hora_chegada)
        self.__hora_chegada = hora_chegada

    def set_valor(self, valor):
        valor =  float(valor)
        self.__valor = valor

    def set_vagas_totais(self, vagas_totais):
        vagas_totais = int(vagas_totais)
        self.__vagas_totais = vagas_totais

    def set_vagas_preenchidas(self, vagas_preenchidas):
        vagas_preenchidas = int(vagas_preenchidas)
        self.__vagas_preenchidas = vagas_preenchidas

    # modifica os dados
    def modificar_dados(self):
        #recebe o tipo de dado que quer modificar
        tipo = input("Qual dado voce quer modificar ")
        #recebe os dados que quer inserir
        dados = input("Quais os dados ")
        #cria um dicionario de todas as funções de alterar dados
        #e coloca o tipo de dado como chave
        funcoes = {"origem":self.set_origem, "destino":self.set_destino, "tipo":self.set_tipo, "data":self.set_data,
                   "hora de saida":self.set_hora_saida, "hora de chegada":self.set_hora_chegada,
                   "valor":self.set_valor, "vagas totais":self.set_vagas_totais,
                   "vagas preenchidas":self.set_vagas_preenchidas}
        #acessa a função para modificar dado pelo tipo e acrescenta o dado que quer modificar
        funcoes[tipo](dados)

    def verificar_disponibilidade(self):
        #pega a data e horario atual
        data_atual = datetime.now()
        #transforma em data
        data_atual = data_atual.date()
        #verifica se a data do passeio é menor do que a data atual e se as fagas foram preenchidas
        #se for retorna True e senão for retorna False
        if self.__data < data_atual and self.__vagas_preenchidas < self.__vagas_totais:
            return True
        return False

    #retorna dados de passeio
    def exibir_dados(self):
        dados = (f'id {self.__id1}'
              f'\n origem {self.__origem}'
              f'\n destino {self.__destino}'
              f'\n data {self.__data}'
              f'\n hora de saida {self.__hora_saida}'
              f'\n hora de chegada {self.__hora_chegada}'
              f'\n valor {self.__valor}'
              f'\n vagas totais {self.__vagas_totais}'
              f'\n vagas preenchidas {self.__vagas_preenchidas}')
        return dados