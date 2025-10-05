# Menu principal do sistema
menu = """
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair 
    
    =>
"""

# Variáveis principais
saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

# Loop principal, roda até o usuário sair
while True:

    opcao = input(menu)
    
    # Verificar opção escolhida
    if opcao == 'd':
        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato += f'Depósito: R$ {valor:.2f}\n'

        else:
            print('Operação falhou! Valor inválido!')

    elif opcao == 's':
        valor = float(input('Informe o valor do saque: '))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print('Operação falhou! Saldo insuficiente!')

        elif excedeu_limite:
            print('Oeração falhou! O valor de saque excedeu o limite de saque diário!')

        elif excedeu_saques:
            print('Operação falhou! Número máximo de sques excedido!')

        elif valor > 0:
            saldo -= valor
            extrato = f'Saque: R$ {valor:.2f}\n'
            numero_saques += 1

        else:
            print('OPerao falhou! Valor informado inválido!')

    elif opcao == 'e':
        print('\n====================== EXTRATO ======================')
        print('Não forma realizadas movimentações!' if not extrato else extrato)
        print(f'\nSaldo: R$ {saldo:.2f}')
        print('=====================================================')

    elif opcao == 'q':
        break

    else:
        print('Operção inválida! Escolha uma um opção válida!')
