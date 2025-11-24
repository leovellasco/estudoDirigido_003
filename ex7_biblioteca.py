class Livro:
    def __init__(self, titulo, autor):

        self.titulo = titulo
        self.autor = autor
        self.disponivel = True  
    def emprestar(self):
        """Marca o livro como indisponível para empréstimo."""
        if self.disponivel:
            self.disponivel = False
            print(f'O livro "{self.titulo}" foi emprestado.')
        else:
            print(f'O livro "{self.titulo}" não está disponível para empréstimo.')

    def devolver(self):
        """Marca o livro como disponível novamente."""
        if not self.disponivel:
            self.disponivel = True
            print(f'O livro "{self.titulo}" foi devolvido e está disponível novamente.')
        else:
            print(f'O livro "{self.titulo}" já está disponível.')

    def __str__(self):
        """Representação do livro para exibição."""
        status = "disponível" if self.disponivel else "indisponível"
        return f'"{self.titulo}" de {self.autor} - {status}'


class Biblioteca:
    def __init__(self):
        """Inicializa a biblioteca com uma lista vazia de livros."""
        self.livros = []

    def adicionar_livro(self, livro):
        """Adiciona um novo livro à biblioteca."""
        self.livros.append(livro)
        print(f'O livro "{livro.titulo}" foi adicionado à biblioteca.')

    def emprestar_livro(self, titulo):
        """Empresta um livro, marcando-o como indisponível se disponível."""
        for livro in self.livros:
            if livro.titulo == titulo:
                livro.emprestar()
                return
        print(f'O livro "{titulo}" não foi encontrado na biblioteca.')

    def listar_disponiveis(self):
        """Lista todos os livros disponíveis para empréstimo."""
        disponiveis = [livro for livro in self.livros if livro.disponivel]
        if disponiveis:
            print("Livros disponíveis para empréstimo:")
            for livro in disponiveis:
                print(f'- {livro}')
        else:
            print("Não há livros disponíveis para empréstimo.")


# Testando o programa

# Criando a biblioteca
biblioteca = Biblioteca()

# Adicionando livros à biblioteca
livro1 = Livro('Dom Casmurro', 'Machado de Assis')
livro2 = Livro('O Primo Basílio', 'José de Alencar')
livro3 = Livro('Memórias Póstumas de Brás Cubas', 'Machado de Assis')

biblioteca.adicionar_livro(livro1)
biblioteca.adicionar_livro(livro2)
biblioteca.adicionar_livro(livro3)

# Listando livros disponíveis
biblioteca.listar_disponiveis()

# Emprestando livros
biblioteca.emprestar_livro('Dom Casmurro')  # Emprestando livro disponível
biblioteca.emprestar_livro('O Primo Basílio')  # Emprestando livro disponível
biblioteca.emprestar_livro('Dom Casmurro')  # Tentando emprestar novamente (indisponível)

# Listando livros disponíveis após empréstimos
biblioteca.listar_disponiveis()

# Devolvendo um livro
livro1.devolver()  # Devolvendo "Dom Casmurro"
biblioteca.listar_disponiveis()  # Verificando novamente os disponíveis

# Emprestando livro novamente
biblioteca.emprestar_livro('Dom Casmurro')  # Agora disponível novamente