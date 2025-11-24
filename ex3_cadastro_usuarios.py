class Usuario:
    def __init__(self, nome, email, senha):

        self.nome = nome
        self.email = email
        self.senha = senha

    def autenticar(self, email, senha):

        if self.email == email and self.senha == senha:
            return f'Login bem-sucedido para {self.nome}!'
        else:
            return 'Email ou senha incorretos.'


usuario1 = Usuario('Leonardo Silva', 'leo@email.com', 'senha123')
usuario2 = Usuario('Aline Pereira', 'aline@email.com', 'senha456')


print(usuario1.autenticar('leo@email.com', 'senha123'))
print(usuario1.autenticar('leo@email.com', 'senha423'))
print(usuario2.autenticar('aline@email.com', 'senha456'))
print(usuario2.autenticar('aline@email.com', 'senha389'))
