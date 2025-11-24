class Produto:
    def __init__(self, nome, preco):

        self.nome = nome
        self.preco = preco

    def __str__(self):

        return f'{self.nome} - R${self.preco:.2f}'


class Pedido:
    def __init__(self):

        self.produtos = []

    def adicionar_produto(self, produto):

        self.produtos.append(produto)

    def listar_produtos(self):

        if not self.produtos:
            print("Nenhum produto no pedido.")
        else:
            print("Produtos no pedido:")
            for produto in self.produtos:
                print(f"- {produto}")

    def valor_total(self):

        total = sum(produto.preco for produto in self.produtos)
        print(f'Valor total do pedido: R${total:.2f}')
        return total


produto1 = Produto('Leite', 5, 00)
produto2 = Produto('Açúcar', 4, 00)
produto3 = Produto('Biscoito', 3.00)


pedido = Pedido()

pedido.adicionar_produto(produto1)
pedido.adicionar_produto(produto2)
pedido.adicionar_produto(produto3)


pedido.listar_produtos()


pedido.valor_total()
