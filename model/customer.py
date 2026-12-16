class Customer:
    def __init__(self, id=None, nome="", cpf="", cep="", logradouro="",
                 numero="", complemento="", bairro="", cidade="", uf="",
                 telefone_fixo="", celular="", email="", ativo=1):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.cep = cep
        self.logradouro = logradouro
        self.numero = numero
        self.complemento = complemento
        self.bairro = bairro
        self.cidade = cidade
        self.uf = uf
        self.telefone_fixo = telefone_fixo
        self.celular = celular
        self.email = email
        self.ativo = ativo