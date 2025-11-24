estoque = []


def adicionar_estoque(nome, qtd, preco):
    # Verificar se o produto já existe no estoque
    for produto in estoque:
        if produto['nome'] == nome:
            produto['quantidade'] += qtd
            print(
                f'Produto {nome} atualizado. Quantidade: {produto["quantidade"]}, Preço: {produto["preco"]}')
            return

    # Se o produto não existir, adiciona um novo
    estoque.append({'nome': nome, 'quantidade': qtd, 'preco': preco})
    print(
        f'Produto {nome} adicionado ao estoque. Quantidade: {qtd}, Preço: {preco}')


def remover_estoque(nome, qtd):
    for produto in estoque:
        if produto['nome'] == nome:
            if produto['quantidade'] >= qtd:
                produto['quantidade'] -= qtd
                print(
                    f'Produto {nome} removido do estoque. Quantidade restante: {produto["quantidade"]}')
                return
            else:
                print(f'Não há quantidade suficiente de {nome} no estoque.')
                return
    print(f'O produto {nome} não foi encontrado no estoque.')

# Função para calcular o valor total de um produto em estoque


def valor_total(nome):
    for produto in estoque:
        if produto['nome'] == nome:
            total = produto['quantidade'] * produto['preco']
            print(f'Valor total de {nome} em estoque: R${total:.2f}')
            return total
    print(f'O produto {nome} não está no estoque.')
    return 0


adicionar_estoque('Leite', 20, 4.00)
adicionar_estoque('Açúcar', 30, 5.00)
remover_estoque('Leite', 10)
valor_total('Leite')
remover_estoque('Açúcar', 20)
valor_total('Açúcar')
