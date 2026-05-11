'''
Como bons Arquitetos, vamos primeiro planejar as nossas Entidades:

Cliente
Terá um nome e um cpf (Cadastro de Pessoas Físicas).

Conta (Mãe/Superclasse)
Terá um numero, um objeto Cliente associado e o __saldo encapsulado. Terá também os métodos genéricos depositar() e
sacar().

ContaCorrente (Filha)
Herda de Conta. Ao sacar(), cobra uma taxa de operação extra (Polimorfismo / Sobrescrita).

ContaPoupanca (Filha)
Herda de Conta. Possui um método novo e exclusivo chamado render_juros().
'''

class Cliente:
    def __init__(self, nome: str, cpf: str):
        self.nome = nome
        self.cpf = cpf

class Conta:
    def __init__(self, numero: str, cliente: Cliente, saldo_inicial: float = 0.0):
        self.numero = numero
        self.cliente = cliente
        self.__saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
        else:
            print("Valor de depósito inválido.")

    def sacar(self, valor):
        if 0 < valor <= self.__saldo:
            self.__saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
            return True
        else:
            print("Saldo insuficiente ou valor inválido.")
            return False

    def get_saldo(self):
        return self.__saldo

    def set_saldo(self, valor):
        self.__saldo = valor

class ContaCorrente(Conta):
    def __init__(self, numero, cliente, saldo_inicial=0):
        super().__init__(numero, cliente, saldo_inicial)

    def sacar(self, valor):
        taxa = 1.00
        valor_total = valor + taxa
        if 0 < valor_total <= self.get_saldo():
            novo_saldo = self.get_saldo() - valor_total
            self.set_saldo(novo_saldo)
            print(f"Saque de R$ {valor:.2f} realizado (Taxa: R$ {taxa:.2f}).")
            return True
        else:
            print("Saldo insuficiente para cobrir o saque e a taxa.")
            return False

class ContaPoupanca(Conta):
    def __init__(self, numero, cliente, saldo_inicial=0):
        super().__init__(numero, cliente, saldo_inicial)

    def render_juros(self):
        juros = self.get_saldo() * 0.01
        novo_saldo = self.get_saldo() + juros
        self.set_saldo(novo_saldo)
        print(f"Juros de R$ {juros:.2f} creditados com sucesso.")
