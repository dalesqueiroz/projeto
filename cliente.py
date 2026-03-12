from pessoa import Pessoa

#cliente herda de pessoa
class Cliente(Pessoa):
    def __init__(self, cpf, nome, email, telefone):
        super().__init__(cpf, nome, email, telefone)
