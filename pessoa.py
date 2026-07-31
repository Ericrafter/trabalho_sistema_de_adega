class Pessoa:

    def __init__(self, cpf, nome, empresa, cargo, telefone, cidade):

       # Construtor da classe.
       # Sempre que uma nova Pessoa é criada,
       # esses valores são armazenados.

        self.cpf = cpf
        self.nome = nome
        self.empresa = empresa
        self.cargo = cargo
        self.telefone = telefone
        self.cidade = cidade

    def to_dict(self):
        
    # Converte o objeto Pessoa em um dicionário.

        return {
            "cpf": self.cpf,
            "nome": self.nome,
            "empresa": self.empresa,
            "cargo": self.cargo,
            "telefone": self.telefone,
            "cidade": self.cidade
        }

    def __str__(self):

        return (
            f"CPF: {self.cpf}\n"
            f"Nome: {self.nome}\n"
            f"Empresa: {self.empresa}\n"
            f"Cargo: {self.cargo}\n"
            f"Telefone: {self.telefone}\n"
            f"Cidade: {self.cidade}"
            )