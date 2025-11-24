class Usuario:
    def __init__(self, nome, saldo_inicial=0):

        self.nome = nome
        self.saldo = saldo_inicial

    def adicionar_saldo(self, valor):

        self.saldo += valor
        print(
            f'{self.nome} recebeu um pagamento de R${valor:.2f}. Saldo atual: R${self.saldo:.2f}')

    def mostrar_saldo(self):

        print(f'{self.nome} tem um saldo de R${self.saldo:.2f}.')


class Pagamento:
    def __init__(self, usuario, valor):

        self.usuario = usuario
        self.valor = valor
        self.status = 'Pendente'

    def processar(self):

        if self.valor > 0:
            self.usuario.adicionar_saldo(self.valor)
            self.status = 'Processado'
            print(
                f'Pagamento de R${self.valor:.2f} foi processado com sucesso!')
        else:
            self.status = 'Falhou'
            print(f'Pagamento de R${self.valor:.2f} falhou. Valor inválido.')

    def mostrar_status(self):

        print(f'Status do pagamento: {self.status}')


usuario1 = Usuario('Lucas', 100)

# Criando um pagamento de R$50 para o usuário
pagamento1 = Pagamento(usuario1, 50)
pagamento1.processar()  # Processando o pagamento

# Mostrando o saldo do usuário após o pagamento
usuario1.mostrar_saldo()

# Criando um pagamento de R$30 para o usuário
pagamento2 = Pagamento(usuario1, 30)
pagamento2.processar()  # Processando o pagamento

# Mostrando o saldo do usuário após o pagamento
usuario1.mostrar_saldo()

# Tentando um pagamento inválido (valor negativo)
pagamento_invalido = Pagamento(usuario1, -20)
pagamento_invalido.processar()  # Tentando processar um pagamento com valor inválido

# Mostrando o status do pagamento inválido
pagamento_invalido.mostrar_status()

# Mostrando o saldo final do usuário
usuario1.mostrar_saldo()
