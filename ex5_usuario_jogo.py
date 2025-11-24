class Jogador:
    def __init__(self, nome, saldo_inicial=0):

        self.nome = nome
        self.saldo = saldo_inicial
        self.itens = []

    def adicionar_saldo(self, valor):

        if valor > 0:
            self.saldo += valor
            print(
                f'{self.nome} adicionou R${valor:.2f} ao saldo. Saldo atual: R${self.saldo:.2f}')
        else:
            print('Valor inválido para adicionar ao saldo.')

    def comprar_item(self, item, preco):

        if preco <= self.saldo:
            self.saldo -= preco
            self.itens.append(item)
            print(f'{self.nome} comprou "{item}". Saldo restante: R${self.saldo:.2f}')
        else:
            print(
                f'{self.nome} não tem saldo suficiente para comprar "{item}". Saldo atual: R${self.saldo:.2f}')

    def listar_itens(self):

        if self.itens:
            print(f'{self.nome} tem os seguintes itens no inventário:')
            for item in self.itens:
                print(f'- {item}')
        else:
            print(f'{self.nome} não tem itens no inventário.')


jogador1 = Jogador('Leo', 100)

jogador1.adicionar_saldo(50)

jogador1.comprar_item('Espada', 120)
jogador1.comprar_item('Escudo', 80)
jogador1.comprar_item('Poção', 30)


jogador1.listar_itens()

jogador1.adicionar_saldo(50)

jogador1.comprar_item('Armadura', 50)

jogador1.listar_itens()
