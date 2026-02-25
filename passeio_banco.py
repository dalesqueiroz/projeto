from conexao import Conexao
from passeio import Passeio


class PasseioBanco:
    def __init__(self):
        self.__mysql = Conexao()

    def adicionar_passeio(self, passeio : Passeio):
        sql = "insert into Passeio(origem, destino, tipo, data, hora_saida, hora_chegada, valor, vagas_totais, vagas_preenchidas) VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s)"
        parametros = (passeio.get_origem(), passeio.get_destino(), passeio.get_tipo(),
                      passeio.get_data(), passeio.get_hora_saida(), passeio.get_hora_chegada(), passeio.get_valor(),
                      passeio.get_vagas_totais(), 0)
        self.__mysql.executar(sql, parametros)

    def remover_passeio(self, id1):
        sql = "DELETE FROM Passeio WHERE id1 = %s"
        parametros = (id1,)
        self.__mysql.executar(sql, parametros)

    def adicionar_vagas(self):
        sql = "UPDATE Passeio SET vagas_preenchidas = vagas_preenchidas + %s"
        parametros = (1,)
        self.__mysql.executar(sql, parametros)

    def listar_passeio(self):
        sql = "SELECT * FROM Passeio"
        passeios = self.__mysql.listar(sql)
        return passeios