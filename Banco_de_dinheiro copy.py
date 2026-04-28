import os

def limpar_tela():
    os.system("cls")

def menu_banco():
    limpar_tela()
    print("--------CREDITBANK---------")
    print("OPÇÕES DISPONÍVEIS:")
    for codigo, nome in Banco_Digital.items():
        print(f"{codigo} - {nome}")
    print("-----------------------------")

limpar_tela()

user_name = []
sacar = []
depositar = []
saldo_bruto = []

def saudacao():
    print(f"Olá, {user_name[0]}!")
    print(f"Olá, {user_name[0]}! Bem-Vindo(a) ao CreditBank!")

user_name_input = input("Digite seu nome para se cadastrar: ").strip().title()
user_name = [user_name_input]
saudacao()

saldo_inicial = float(input("Digite seu saldo inicial: R$ "))
saldo_atual = saldo_inicial
input("\nPressione ENTER para continuar...")

Banco_Digital = {
    1: "sacar",
    2: "depositar",
    3: "saldo",
    5: "sair"
}

while True:
    menu_banco()
    
    try:
        codigo = int(input("\nDigite o número da opção: "))
        
        if codigo == 5:
            limpar_tela()
            print("Obrigado por usar o CreditBank!")
            print("Se quiser mais, estarei disponível!")
            input("\nPressione ENTER para sair...")
            break
        
        if codigo not in Banco_Digital:
            print("Opção inválida!")
            input("\nPressione ENTER para continuar...")
            continue
        
        nome = Banco_Digital[codigo]
        print(f"{nome.upper()} foi escolhido!")
        input("\nPressione ENTER para continuar...")
        
        limpar_tela()
        
        if codigo == 1:
            print(f"SALDO ATUAL: R$ {saldo_atual:.2f}")
            valor = float(input("Digite o valor à sacar: R$ "))
            if valor <= saldo_atual:
                saldo_atual -= valor
                sacar.append(valor)
                print(f"Saque de R$ {valor:.2f} realizado!")
                print(f"Saldo: R$ {saldo_atual:.2f}")
            else:
                print("Saldo insuficiente!")
        
        elif codigo == 2:
            valor = float(input("Digite o valor para depositar: R$ "))
            saldo_atual += valor
            depositar.append(valor)
            print(f"Depósito de R$ {valor:.2f} realizado!")
            print(f"Saldo: R$ {saldo_atual:.2f}")
        
        elif codigo == 3:
            print(f"Saldo atual: R$ {saldo_atual:.2f}")
            print(f"Histórico de saques: {sum(sacar):.2f}")
            print(f"Histórico de depósitos: {sum(depositar):.2f}")
        
        input("\nPressione ENTER para voltar ao menu...")
        
    except ValueError:
        print("Digite apenas números!")
        input("\nPressione ENTER para continuar...")