from Banco import Cliente, ContaCorrente, ContaPoupanca

def menu():
    print("\n" + "="*30)
    print("      CAIXA ELETRÔNICO")
    print("="*30)
    print("1. Ver Saldo")
    print("2. Depositar")
    print("3. Sacar")
    print("4. Render Juros (Apenas Poupança)")
    print("5. Sair")
    print("="*30)
    return input("Escolha uma opção: ")

def main():
    # Criando Cliente e Conta fictícios
    cliente = Cliente("João Silva", "123.456.789-00")
    
    print("Bem-vindo ao Sistema Bancário!")
    tipo_conta = input("Deseja abrir uma (C)onta Corrente ou (P)oupança? ").upper()
    
    if tipo_conta == 'C':
        conta = ContaCorrente("001", cliente, 100)
        print(f"Conta Corrente aberta para {cliente.nome}.")
    else:
        conta = ContaPoupanca("002", cliente, 100)
        print(f"Conta Poupança aberta para {cliente.nome}.")

    while True:
        opcao = menu()
        
        match opcao:
            case "1":
                print(f"Saldo atual: R$ {conta.get_saldo():.2f}")
            
            case "2":
                try:
                    valor = float(input("Digite o valor para depósito: "))
                    conta.depositar(valor)
                except ValueError:
                    print("Valor inválido.")
            
            case "3":
                try:
                    valor = float(input("Digite o valor para saque: "))
                    conta.sacar(valor)
                except ValueError:
                    print("Valor inválido.")
            
            case "4":
                if isinstance(conta, ContaPoupanca):
                    conta.render_juros()
                else:
                    print("Opção inválida para este tipo de conta.")
            
            case "5":
                print("Obrigado por utilizar nosso banco. Até logo!")
                break
            
            case _:
                print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
