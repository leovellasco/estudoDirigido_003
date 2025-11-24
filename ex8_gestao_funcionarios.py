class Funcionario:
    def __init__(self, nome, cargo, salario):

        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def aumentar_salario(self, percentual):
        """
        Aumenta o salário do funcionário com base em um percentual.

        :param percentual: Percentual de aumento (em %)
        """
        if percentual <= 0:
            print("Percentual de aumento deve ser maior que zero.")
            return

        # Calcula o aumento
        aumento = self.salario * (percentual / 100)
        novo_salario = self.salario + aumento

        # Atualiza o salário do funcionário
        self.salario = novo_salario

        print(
            f'O salário de {self.nome} ({self.cargo}) foi aumentado em {percentual}%.')
        print(f'Novo salário: R${self.salario:.2f}')

    def mostrar_informacoes(self):
        """Exibe as informações do funcionário (nome, cargo e salário)."""
        print(
            f'Nome: {self.nome}, Cargo: {self.cargo}, Salário: R${self.salario:.2f}')


# Testando o programa

# Criando um funcionário
funcionario1 = Funcionario('Lucas Silva', 'Desenvolvedor', 5000.00)

# Exibindo informações do funcionário
funcionario1.mostrar_informacoes()

# Aumentando o salário em 10%
funcionario1.aumentar_salario(10)

# Exibindo as informações após aumento
funcionario1.mostrar_informacoes()

# Tentando aumentar o salário com um percentual inválido
funcionario1.aumentar_salario(-5)
