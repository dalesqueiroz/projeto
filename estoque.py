from passeio import Passeio

class Estoque:
    def __init__(self):
        self.__id1 = 1
        self.__passeio = {}

    def get_passeio(self):
        return self.__passeio

    #adiciona passeio ao dicionario de passeio
    def adicionar_passeio(self, passeio : Passeio):
        dicionario = {passeio.get_id() : passeio}
        self.__passeio.update(dicionario)

    #verifica se passeio esta no dicionario de passeio, se estiver remove,
    #senão estiver retorna None
    def remover_passeio(self, id1):
        self.__passeio.pop(id1, None)