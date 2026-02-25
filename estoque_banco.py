from conexao import Conexao
class EstoqueBanco:
    def __init__(self):
        self.__mysql = Conexao()

    def adicionar_passeio(self, id1):
        sql = "insert into Passeio_Estoque(id_estoque, id_passeio) values (%s, %s)"
        parametros = (1, id1)
        self.__mysql.executar(sql, parametros)

    def listar_passeio(self):
        sql = "select * from Passeio inner join Passeio_Estoque on Passeio.id1 = Passeio_Estoque.id_passeio"
        passeio = self.__mysql.listar(sql)
        return passeio

    def remover_estoque_passeio(self, id1):
        sql = "DELETE FROM Passeio_Estoque WHERE id_passeio = %s"
        parametros = (id1,)
        self.__mysql.executar(sql, parametros)

    def remover_passeio(self, id1):
        sql = "DELETE FROM Passeio WHERE id1 = %s"
        parametros = (id1,)
        self.__mysql.executar(sql, parametros)

    def adicionar_estoque(self):
        sql = "INSERT INTO Estoque(id1) VALUES (%s)"
        parametros = (1,)
        self.__mysql.executar(sql, parametros)

    def listar_estoque(self):
        sql = "SELECT * FROM Estoque"
        estoque = self.__mysql.listar(sql)
        return estoque