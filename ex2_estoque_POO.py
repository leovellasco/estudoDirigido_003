class Produto:
    def __init__(self, nome, preco, quantidade=0):

        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def adicionar(self, qtd):

        self.quantidade += qtd
        print(
            f'{qtd} unidades de {self.nome} adicionadas. Estoque atual: {self.quantidade}')

    def remover(self, qtd):

        if self.quantidade >= qtd:
            self.quantidade -= qtd
            print(
                f'{qtd} unidades de {self.nome} removidas. Estoque atual: {self.quantidade}')
        else:
            print(
                f'Não há estoque suficiente de {self.nome} para remover {qtd} unidades.')

    def valor_total(self):

        total = self.quantidade * self.preco
        print(f'Valor total de {self.nome} no estoque: R${total:.2f}')
        return total


produto1 = Produto('Leite', 4.00, 20)
produto2 = Produto('Açúcar', 5.00, 30)


produto1.adicionar(20)      
produto1.remover(10)        
produto1.valor_total()      

produto2.adicionar(15)      
produto2.remover(5)        
produto2.valor_total()      
